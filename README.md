# 🎓 Calculadora de Notas — LigaDS UNICAMP

![UNICAMP](https://img.shields.io/badge/Institui%C3%A7%C3%A3o-UNICAMP-red)
![LigaDS](https://img.shields.io/badge/Liga-LigaDS-blue)
![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit)
![Gemini](https://img.shields.io/badge/AI-Gemini%20API-8E75B2?logo=googlegemini)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen)

> **Resumo Executivo:** Aplicação web interativa desenvolvida em Python e Streamlit para automatizar o cálculo de médias acadêmicas ponderadas e simular a nota necessária nas avaliações futuras para aprovação, contando com extração automatizada de critérios de avaliação via IA (Gemini API).

🔗 **[Acesse a Calculadora Interativa (Live Demo)](#)** *(adicione o link do Streamlit Cloud quando publicar)*

---

## 📌 Contexto e Objetivos

No ambiente universitário, lidar com diferentes critérios de avaliação, pesos distintos e regras de exame final dificulta o planejamento dos estudos e gera insegurança sobre o desempenho necessário ao longo do semestre.

- **Automação de Médias:** Calcular rapidamente médias parciais e finais com pesos personalizados.
- **Simulação de Aprovação:** Indicar exatamente quanto o estudante precisa tirar nas próximas provas para ser aprovado direto ou ir para exame.
- **Extração Inteligente de Critérios:** Utilizar processamento de texto e integração com LLM (Gemini) para interpretar regras de avaliação das disciplinas.
- **Capacitação Técnica:** Desenvolver habilidades práticas da equipe em Python modular, integração de APIs e front-end interativo com Streamlit.

---

## 🗂️ Estrutura do Repositório

```text
├── images/                 # Capturas de tela da interface para documentação
├── src/                    # Código-fonte da aplicação
│   ├── app.py              # Interface principal e dashboard interativo (Streamlit)
│   ├── calculadora.py      # Regras de negócio, cálculo de médias e metas de aprovação
│   ├── extrator.py         # Módulo de extração e estruturação dos critérios das matérias
│   └── gemini_client.py    # Cliente de integração com a API do Google Gemini
├── .env.example            # Modelo de configuração das variáveis de ambiente
├── .gitignore              # Arquivos sensíveis e temporários ignorados pelo Git
├── requirements.txt        # Dependências e bibliotecas do projeto
└── README.md               # Documentação principal do projeto
```

---

## 🚀 Cronograma de Desenvolvimento (Sprints)

### 🔹 Sprint 1 — Planejamento e Escopo Funcional
- Definição da arquitetura do projeto, levantamento das regras de cálculo de médias ponderadas e mapeamento das funcionalidades essenciais para estudantes.

### 🔹 Sprint 2 — Lógica de Cálculo e Estruturação de Dados
- Implementação do motor de cálculo (`src/calculadora.py`), módulo de extração de critérios (`src/extrator.py`) e integração com inteligência artificial (`src/gemini_client.py`).

### 🔹 Sprint 3 — Prototipação de Interface (UX/UI)
- Planejamento do fluxo de interação do usuário e organização visual dos campos de entrada e indicadores de aprovação.

### 🔹 Sprint 4 — Desenvolvimento Front-end e Integração (Streamlit)
- Construção da aplicação interativa completa (`src/app.py`), conectando a interface visual aos módulos de cálculo e extração.

---

## 🖼️ Demonstração da Interface

*(Adicione capturas de tela da aplicação rodando na pasta `images/` e atualize o link abaixo)*

![Tela Principal da Calculadora](images/preview_calculadora.png)

---

## ▶️ Como Executar Localmente (Passo a Passo)

> **Pré-requisitos:** Ter o [Python](https://www.python.org/downloads/) (marque *"Add python.exe to PATH"* na instalação), o [Git](https://git-scm.com/downloads) e uma chave de API do [Google AI Studio (Gemini)](https://aistudio.google.com/).

1. **Abra o terminal na pasta desejada:**
   * No Windows, abra o Explorador de Arquivos, entre na pasta onde deseja salvar o projeto (ex: `Documentos`), clique na barra de endereço lá em cima, digite `cmd` e pressione **Enter**.

2. **Baixe o projeto (clone) e entre na pasta dele:**
   *(Execute um comando por vez, apertando **Enter** após cada linha)*
   ```bash
   git clone https://github.com/LigaDS-UNICAMP/Calculadora-de-Notas.git
   ```
   ```bash
   cd Calculadora-de-Notas
   ```

3. **Crie um ambiente virtual isolado (`venv`):**
   ```bash
   python -m venv venv
   ```

4. **Ative o ambiente virtual:**
   * **No Windows (Prompt de Comando / CMD):**
```bash
venv\Scripts\activate
```
   * **No Linux / macOS:**
```bash
source venv/bin/activate
```
   *(Você saberá que funcionou quando aparecer `(venv)` no início da linha do terminal.)*

5. **Instale as bibliotecas necessárias:**
   ```bash
   pip install -r requirements.txt
   ```

6. **Configure a variável de ambiente (`.env`):**
   * Copie o arquivo `.env.example` e renomeie a cópia para `.env`.
   * Abra o arquivo `.env` e insira a sua chave da API do Gemini conforme o modelo indicado no `.env.example`.

7. **Execute a aplicação interativa:**
   ```bash
   streamlit run src/app.py
   ```
   * Se o terminal pedir seu e-mail na primeira vez, basta apertar **Enter** em branco. A aplicação abrirá automaticamente no navegador (`http://localhost:8501`).

---

## 👥 Equipe Responsável

- **Gustavo Hideki Kato** — *Responsável pelo Projeto / Desenvolvimento* · [GitHub](https://github.com/)
- **Liga de Ciência de Dados (UNICAMP)** — *Gestão & Revisão Técnica*
