from dotenv import load_dotenv
import streamlit as st

from calculadora import calcular_notas
from extrator import extrair_imagem, extrair_pdf, obter_preview_pdf
from gemini_client import extrair_criterios, obter_chave_api

load_dotenv()

st.set_page_config(
    page_title="Calculadora de Notas — UNICAMP",
    page_icon="\U0001f393",
    layout="wide",
)

st.title("Calculadora de Notas UNICAMP")
st.caption("Faça upload da ementa da disciplina para calcular as notas necessárias nas avaliações restantes.")

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("Configuração")
    chave_sidebar = st.text_input(
        "Chave da API Gemini",
        type="password",
        help="Opcional se configurada no arquivo .env ou em st.secrets (Streamlit Cloud).",
    )
    st.markdown("[Obter chave gratuita no Google AI Studio](https://aistudio.google.com)")

    st.divider()

    if st.button("Reiniciar tudo", use_container_width=True):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()

# ---------------------------------------------------------------------------
# Tela 1 — Upload e extração
# ---------------------------------------------------------------------------
if "criterios" not in st.session_state:
    st.subheader("1. Faça upload da ementa")

    arquivo = st.file_uploader(
        "Ementa da disciplina",
        type=["pdf", "png", "jpg", "jpeg"],
        help="Aceita PDF (texto ou escaneado) e imagens.",
    )

    if arquivo is not None:
        # Persistir bytes no session_state para sobreviver ao rerun
        if st.session_state.get("_arquivo_nome") != arquivo.name:
            st.session_state._arquivo_bytes = arquivo.read()
            st.session_state._arquivo_nome = arquivo.name

        arquivo_bytes = st.session_state._arquivo_bytes
        nome = arquivo.name.lower()

        col_prev, _ = st.columns([2, 1])
        with col_prev:
            if nome.endswith(".pdf"):
                st.caption("Primeira página do PDF:")
                st.image(obter_preview_pdf(arquivo_bytes), use_container_width=True)
            else:
                st.caption("Imagem enviada:")
                st.image(arquivo_bytes, use_container_width=True)

        if st.button("Extrair Critérios da Ementa", type="primary"):
            chave = obter_chave_api(chave_sidebar)
            if not chave:
                st.error(
                    "Insira a chave da API Gemini no sidebar ou configure o arquivo .env"
                )
            else:
                if nome.endswith(".pdf"):
                    conteudo = extrair_pdf(arquivo_bytes)
                else:
                    mime = "image/png" if nome.endswith(".png") else "image/jpeg"
                    conteudo = extrair_imagem(arquivo_bytes, mime)

                with st.spinner("Analisando ementa com Gemini..."):
                    try:
                        criterios = extrair_criterios(
                            conteudo["tipo"],
                            conteudo["conteudo"],
                            conteudo.get("mime", ""),
                            chave,
                        )
                        st.session_state.criterios = criterios
                        st.rerun()
                    except Exception as exc:
                        st.error(f"Erro ao analisar a ementa: {exc}")

# ---------------------------------------------------------------------------
# Telas 2 e 3 — Inserção de notas e resultados
# ---------------------------------------------------------------------------
else:
    criterios = st.session_state.criterios
    nota_minima = criterios.get("nota_minima_aprovacao") or 5.0
    avaliacoes_config = criterios.get("avaliacoes", [])
    disciplina = criterios.get("disciplina") or "Disciplina não identificada"

    with st.expander("Ver critérios extraídos pela IA", expanded=False):
        st.json(criterios)

    if not avaliacoes_config:
        st.warning("Nenhuma avaliação foi identificada. Tente com outro documento.")
        if st.button("Tentar novamente"):
            del st.session_state.criterios
            st.rerun()
    else:
        st.subheader(f"2. Insira suas notas — {disciplina}")
        st.caption(f"Nota mínima para aprovação: **{nota_minima}**")

        # --- Formulário de notas ---
        avaliacoes_input = []
        for i, aval in enumerate(avaliacoes_config):
            c_nome, c_nota, c_check = st.columns([4, 2, 2])

            with c_nome:
                st.markdown(f"**{aval['nome']}**  \npeso: {aval['peso']:.0%}")

            with c_check:
                pendente = st.checkbox(
                    "Ainda não realizada",
                    key=f"pendente_{i}",
                    value=True,
                )

            with c_nota:
                nota_max = float(aval.get("nota_maxima") or 10)
                nota = st.number_input(
                    f"Nota (0–{nota_max:.0f})",
                    min_value=0.0,
                    max_value=nota_max,
                    step=0.1,
                    key=f"nota_{i}",
                    disabled=pendente,
                )

            avaliacoes_input.append(
                {
                    "nome": aval["nome"],
                    "peso": aval["peso"],
                    "nota_maxima": nota_max,
                    "nota": nota if not pendente else 0.0,
                    "pendente": pendente,
                }
            )

        if st.button("Calcular", type="primary"):
            st.session_state.resultado = calcular_notas(avaliacoes_input, criterios)

        # --- Tela 3 — Resultados ---
        if "resultado" in st.session_state:
            r = st.session_state.resultado

            st.divider()
            st.subheader("3. Resultados")

            # Métricas principais
            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("Média Atual", f"{r['media_atual']:.2f}")
            with c2:
                mn = r.get("media_necessaria")
                st.metric("Média Necessária", f"{mn:.2f}" if mn is not None else "—")
            with c3:
                st.metric("Peso Restante", f"{r['peso_restante']:.0%}")

            # Tabela de notas necessárias por avaliação pendente
            if r["notas_necessarias"]:
                st.subheader("Notas necessárias por avaliação pendente")
                st.dataframe(
                    r["notas_necessarias"],
                    column_config={
                        "nome": "Avaliação",
                        "nota_minima": st.column_config.NumberColumn(
                            "Nota Mínima Necessária", format="%.2f"
                        ),
                    },
                    use_container_width=True,
                    hide_index=True,
                )

            # Três cenários
            st.subheader("Cenários")
            cn = r["cenarios"]
            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("Melhor Caso", f"{cn['melhor']:.2f}")
                st.caption("Nota máxima em todas as pendentes")
            with c2:
                st.metric("Cenário Realista", f"{cn['realista']:.2f}")
                st.caption("Distribuição igual entre pendentes")
            with c3:
                st.metric("Pior Caso", f"{cn['pior']:.2f}")
                st.caption("Zero em todas, máximo em uma")

            # Status final
            status = r["status"]
            if status == "APROVADO":
                st.success("APROVADO — Sua média já garante a aprovação!")
            elif status == "ATENCAO":
                st.warning("ATENÇÃO — Aprovação possível, mas exige bom desempenho.")
            else:
                st.error("RECUPERAÇÃO / REPROVADO — Aprovação matematicamente impossível.")
