# Calculadora de Notas UNICAMP

Aplicativo Streamlit que extrai os critérios de avaliação de uma ementa de disciplina via Google Gemini e calcula as notas necessárias nas avaliações restantes para aprovação.

---

## Como obter a chave da API Gemini (gratuita)

1. Acesse [Google AI Studio](https://aistudio.google.com)
2. Faça login com sua conta Google
3. Clique em **Get API Key** → **Create API Key**
4. Copie a chave gerada (começa com `AIza...`)

---

## Instalação

```bash
git clone https://github.com/seu-usuario/calculadora-notas-unicamp.git
cd calculadora-notas-unicamp
pip install -r requirements.txt
```

---

## Configuração

Copie o arquivo de exemplo e adicione sua chave:

```bash
cp .env.example .env
```

Edite `.env`:

```
GEMINI_API_KEY=AIzaSua_chave_aqui
```

> Alternativa: insira a chave diretamente no campo **Chave da API Gemini** na barra lateral do app — útil para compartilhar com colegas sem precisar configurar o .env.

---

## Como rodar localmente

```bash
streamlit run app.py
```

Acesse `http://localhost:8501` no navegador.

---

## Deploy gratuito no Streamlit Cloud

1. Faça fork deste repositório no GitHub
2. Acesse [share.streamlit.io](https://share.streamlit.io) e conecte sua conta GitHub
3. Selecione o repositório e o arquivo `app.py` como ponto de entrada
4. Em **Advanced settings → Secrets**, adicione:

```toml
GEMINI_API_KEY = "AIzaSua_chave_aqui"
```

5. Clique em **Deploy**

---

## Como usar

1. Faça upload da ementa da disciplina (PDF ou imagem PNG/JPG)
2. Clique em **Extrair Critérios da Ementa** — o Gemini identifica as avaliações e pesos automaticamente
3. Insira as notas das avaliações já realizadas (desmarque "Ainda não realizada")
4. Clique em **Calcular** para ver:
   - Sua média atual e a média necessária nas provas restantes
   - Nota mínima por avaliação pendente
   - Três cenários (melhor caso, realista e pior caso)
   - Status: **APROVADO**, **ATENÇÃO** ou **REPROVADO**

---

## Estrutura do projeto

```
calculadora-notas-unicamp/
├── app.py               # Aplicação Streamlit (ponto de entrada)
├── gemini_client.py     # Wrapper para chamadas ao Gemini
├── calculadora.py       # Lógica de cálculo de notas (puro Python)
├── extrator.py          # Extração de conteúdo de PDF e imagem
├── .streamlit/
│   └── config.toml      # Tema visual (azul UNICAMP)
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```
