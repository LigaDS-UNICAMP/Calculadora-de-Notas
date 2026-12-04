import io
import json
import os

import streamlit as st
from google import genai
from google.genai import types
from PIL import Image


def obter_chave_api(chave_sidebar: str = "") -> str | None:
    """Resolve a chave da API na ordem: sidebar > st.secrets > variável de ambiente."""
    if chave_sidebar:
        return chave_sidebar
    try:
        return st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        pass
    return os.getenv("GEMINI_API_KEY")


_PROMPT_EXTRACAO = (
    "Extraia as avaliações e pesos da ementa. Retorne SOMENTE este JSON:\n"
    '{{"disciplina": "nome ou null", "nota_minima_aprovacao": numero_ou_null, '
    '"avaliacoes": [{{"nome": "Prova 1", "peso": 0.4, "nota_maxima": 10}}]}}\n'
    "Ementa: {conteudo}"
)

_PROMPT_CORRECAO = (
    "O JSON anterior era inválido. Retorne APENAS JSON válido, sem markdown:\n"
    '{{"disciplina": null, "nota_minima_aprovacao": null, '
    '"avaliacoes": [{{"nome": "nome", "peso": 0.4, "nota_maxima": 10}}]}}\n'
    "Conteúdo: {conteudo}"
)


def _limpar_json(texto: str) -> str:
    """Remove blocos de markdown caso o modelo os inclua mesmo sendo instruído a não."""
    texto = texto.strip()
    if "```" not in texto:
        return texto
    for bloco in texto.split("```"):
        bloco = bloco.removeprefix("json").strip()
        if bloco.startswith("{"):
            return bloco
    return texto


@st.cache_data(show_spinner=False)
def extrair_criterios(tipo: str, conteudo: bytes | str | list, mime_type: str, chave_api: str) -> dict:
    """
    Envia a ementa ao Gemini e retorna os critérios de avaliação como dict.
    Faz no máximo duas chamadas: primeira tentativa + correção se o JSON vier inválido.
    """
    cliente = genai.Client(api_key=chave_api)

    def montar_conteudo(prompt_template: str) -> list:
        if tipo == "texto":
            return [prompt_template.format(conteudo=conteudo)]
        if tipo == "imagem":
            pil_img = Image.open(io.BytesIO(conteudo))
            return [prompt_template.format(conteudo="[ver imagem anexada]"), pil_img]
        # PDF escaneado com múltiplas páginas
        partes = [prompt_template.format(conteudo=f"[ver {len(conteudo)} páginas anexadas]")]
        for img_bytes in conteudo:
            partes.append(Image.open(io.BytesIO(img_bytes)))
        return partes

    config = types.GenerateContentConfig(
        system_instruction=(
            "Você é um extrator de critérios de avaliação acadêmica. "
            "Responda APENAS com JSON válido, sem markdown, sem explicações."
        )
    )

    # Primeira tentativa
    try:
        resposta = cliente.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=montar_conteudo(_PROMPT_EXTRACAO),
            config=config,
        )
        return json.loads(_limpar_json(resposta.text))
    except json.JSONDecodeError:
        pass

    # Segunda tentativa com prompt de correção
    try:
        resposta = cliente.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=montar_conteudo(_PROMPT_CORRECAO),
            config=config,
        )
        return json.loads(_limpar_json(resposta.text))
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Não foi possível extrair critérios válidos após duas tentativas: {exc}"
        ) from exc
