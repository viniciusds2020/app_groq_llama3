# Llama Assistant

Chatbot inteligente com interface moderna construido com Streamlit e modelo Llama 3.1 via Groq API.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![LangChain](https://img.shields.io/badge/LangChain-0.3+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Funcionalidades

- Chat interativo com modelo Llama 3.1 8B Instant
- Memoria de conversacao (ultimas 6 interacoes)
- Interface moderna com design responsivo
- Sidebar com estatisticas e configuracoes
- Respostas em portugues brasileiro
- Botao para limpar conversa

## Pre-requisitos

- Python 3.9 ou superior
- Conta na [Groq](https://console.groq.com/) para obter API key gratuita

## Instalacao

1. Clone o repositorio:

```bash
git clone https://github.com/seu-usuario/llama-assistant.git
cd llama-assistant
```

2. Crie e ative um ambiente virtual:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

3. Instale as dependencias:

```bash
pip install -r requirements.txt
```

4. Configure as variaveis de ambiente:

```bash
cp .env.example .env
```

5. Edite o arquivo `.env` e adicione sua API key do Groq:

```env
GROQ_API_KEY=sua_api_key_aqui
```

## Como Usar

Execute o aplicativo:

```bash
streamlit run app.py
```

Acesse `http://localhost:8501` no navegador.

## Estrutura do Projeto

```
llama-assistant/
├── app.py              # Aplicacao principal
├── requirements.txt    # Dependencias Python
├── .env.example        # Exemplo de variaveis de ambiente
├── .env                # Suas credenciais (nao commitado)
├── .gitignore          # Arquivos ignorados pelo Git
├── LICENSE             # Licenca MIT
└── README.md           # Documentacao
```

## Tecnologias Utilizadas

| Tecnologia | Descricao |
|------------|-----------|
| [Streamlit](https://streamlit.io/) | Framework para criar interfaces web |
| [LangChain](https://langchain.com/) | Framework para aplicacoes com LLMs |
| [Groq](https://groq.com/) | API de inferencia ultra-rapida |
| [Llama 3.1](https://ai.meta.com/llama/) | Modelo de linguagem da Meta AI |

## Configuracoes

O modelo pode ser configurado editando as variaveis no inicio do arquivo `app.py`:

```python
MODEL_NAME = "llama-3.1-8b-instant"  # Modelo utilizado
TEMPERATURE = 0.7                     # Criatividade (0.0 - 1.0)
```

### Modelos Disponiveis no Groq

- `llama-3.1-8b-instant` - Rapido e eficiente
- `llama-3.1-70b-versatile` - Mais poderoso
- `mixtral-8x7b-32768` - Alternativa Mistral

## Contribuicao

Contribuicoes sao bem-vindas! Sinta-se a vontade para abrir issues ou pull requests.

1. Faca um fork do projeto
2. Crie sua branch de feature (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudancas (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## Licenca

Este projeto esta licenciado sob a Licenca MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

---

Desenvolvido com :purple_heart: usando Streamlit e Groq
