import streamlit as st
from decouple import config, UndefinedValueError
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

# Configurações
MODEL_NAME = "llama-3.1-8b-instant"
TEMPERATURE = 0.7

# CSS customizado
CUSTOM_CSS = """
<style>
    /* Fonte base maior */
    html, body, [class*="css"] {
        font-size: 18px;
    }

    /* Container principal */
    .main {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    }

    /* Header */
    .header-container {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem 2.5rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }

    .header-title {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        text-align: center;
    }

    .header-subtitle {
        color: rgba(255,255,255,0.9);
        font-size: 1.1rem;
        text-align: center;
        margin-top: 0.5rem;
    }

    /* Estatísticas customizadas */
    .stats-container {
        display: flex;
        gap: 1rem;
        margin-bottom: 1.5rem;
    }

    .stat-card {
        flex: 1;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.2rem;
        border-radius: 12px;
        text-align: center;
    }

    .stat-value {
        color: white;
        font-size: 2.5rem;
        font-weight: 800;
        line-height: 1;
        margin-bottom: 0.3rem;
    }

    .stat-label {
        color: rgba(255,255,255,0.9);
        font-size: 0.95rem;
        font-weight: 500;
    }

    /* Métricas do Streamlit na sidebar */
    [data-testid="stSidebar"] [data-testid="stMetricValue"] {
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        color: #667eea !important;
    }

    [data-testid="stSidebar"] [data-testid="stMetricLabel"] {
        font-size: 1rem !important;
        color: rgba(255,255,255,0.9) !important;
    }

    /* Estilo do chat */
    .stChatMessage {
        border-radius: 15px !important;
        margin-bottom: 1rem !important;
        font-size: 1.1rem !important;
    }

    .stChatMessage p {
        font-size: 1.1rem !important;
        line-height: 1.6 !important;
    }

    /* Input do chat */
    .stChatInput {
        border-radius: 25px !important;
    }

    .stChatInput input {
        font-size: 1.1rem !important;
    }

    /* Botões */
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1.05rem;
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }

    [data-testid="stSidebar"] .stMarkdown {
        color: white;
    }

    /* Título principal da sidebar */
    [data-testid="stSidebar"] .stMarkdown h2 {
        font-size: 1.8rem !important;
        color: white !important;
        margin-bottom: 0.5rem !important;
    }

    [data-testid="stSidebar"] .stMarkdown h3 {
        font-size: 1.25rem !important;
        color: rgba(255,255,255,0.95) !important;
    }

    /* Expander na sidebar - Sobre o Modelo */
    [data-testid="stSidebar"] [data-testid="stExpander"] {
        background-color: rgba(255,255,255,0.1) !important;
        border-radius: 10px !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
    }

    [data-testid="stSidebar"] [data-testid="stExpander"] summary {
        color: white !important;
        font-size: 1.1rem !important;
        font-weight: 500 !important;
    }

    [data-testid="stSidebar"] [data-testid="stExpander"] summary:hover {
        color: #667eea !important;
    }

    [data-testid="stSidebar"] [data-testid="stExpander"] [data-testid="stMarkdownContainer"] {
        color: rgba(255,255,255,0.95) !important;
    }

    [data-testid="stSidebar"] [data-testid="stExpander"] p,
    [data-testid="stSidebar"] [data-testid="stExpander"] li,
    [data-testid="stSidebar"] [data-testid="stExpander"] strong {
        color: rgba(255,255,255,0.95) !important;
        font-size: 1rem !important;
    }

    [data-testid="stSidebar"] [data-testid="stExpander"] a {
        color: #667eea !important;
    }

    /* Slider */
    [data-testid="stSidebar"] .stSlider label {
        font-size: 1.05rem !important;
        color: rgba(255,255,255,0.9) !important;
    }

    /* Footer */
    .footer-text {
        text-align: center;
        color: #aaa;
        font-size: 0.95rem;
        padding: 1rem;
    }
</style>
"""


def get_api_key():
    """Obtém a API key de forma segura."""
    try:
        return config("GROQ_API_KEY")
    except UndefinedValueError:
        return None


def create_chat_chain(api_key):
    """Cria o chain de chat."""
    llm = ChatGroq(
        temperature=TEMPERATURE,
        groq_api_key=api_key,
        model_name=MODEL_NAME
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", """Você é um assistente de IA chamado Llama Assistant. Você está
        atualmente tendo uma conversa com um humano. Responda às perguntas
        em um tom amigável e também no idioma português do Brasil.
        Seja prestativo, claro e conciso em suas respostas."""),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{question}")
    ])

    return prompt | llm


def get_chat_history():
    """Converte mensagens do session_state para formato LangChain."""
    history = []
    for msg in st.session_state.messages[1:]:
        if msg["role"] == "user":
            history.append(HumanMessage(content=msg["content"]))
        else:
            history.append(AIMessage(content=msg["content"]))
    return history[-12:]


def init_session_state():
    """Inicializa o estado da sessão."""
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Olá! Sou o **Llama Assistant**, seu assistente virtual com IA. Como posso ajudar você hoje?"
            }
        ]


def display_messages():
    """Exibe todas as mensagens do histórico."""
    for message in st.session_state.messages:
        avatar = "🦙" if message["role"] == "assistant" else "👤"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])


def setup_sidebar():
    """Configura a sidebar."""
    with st.sidebar:
        st.markdown("## 🦙 Llama Assistant")
        st.markdown("---")

        # Métricas com HTML customizado
        st.markdown("### 📊 Estatísticas")

        msg_count = len(st.session_state.get("messages", [])) - 1
        st.markdown(f"""
            <div class="stats-container">
                <div class="stat-card">
                    <div class="stat-value">{max(0, msg_count)}</div>
                    <div class="stat-label">Mensagens</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">8B</div>
                    <div class="stat-label">Modelo</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # Configurações
        st.markdown("### ⚙️ Configurações")

        # Slider de temperatura (visual apenas)
        temp = st.slider(
            "Criatividade",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.1,
            help="Controla a criatividade das respostas"
        )

        st.markdown("---")

        # Botão de limpar conversa
        if st.button("🗑️ Limpar Conversa", use_container_width=True):
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": "Conversa reiniciada! Como posso ajudar você?"
                }
            ]
            st.rerun()

        st.markdown("---")

        # Sobre
        with st.expander("ℹ️ Sobre o Modelo"):
            st.markdown("""
            **Llama 3.1 8B Instant**

            - Desenvolvido pela Meta AI
            - Modelo de código aberto
            - Contexto de 128K tokens
            - Otimizado para velocidade

            [Saiba mais](https://ai.meta.com/llama/)
            """)

        # Footer da sidebar
        st.markdown("---")
        st.markdown(
            "<div class='footer-text'>Powered by Groq & LangChain</div>",
            unsafe_allow_html=True
        )


def setup_page():
    """Configura a página do Streamlit."""
    st.set_page_config(
        page_title="Llama Assistant | DFS",
        page_icon="🦙",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Injeta CSS customizado
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    # Header customizado
    st.markdown("""
        <div class="header-container">
            <p class="header-title">🦙 Llama Assistant</p>
            <p class="header-subtitle">Assistente Virtual com IA | Powered by Llama 3.1 | DFS</p>
        </div>
    """, unsafe_allow_html=True)


def main():
    """Função principal do aplicativo."""
    setup_page()
    init_session_state()
    setup_sidebar()

    # Verifica a API key
    api_key = get_api_key()
    if not api_key:
        st.error("""
        ⚠️ **API Key não configurada!**

        1. Crie um arquivo `.env` na raiz do projeto
        2. Adicione: `GROQ_API_KEY=sua_chave_aqui`
        3. Obtenha sua chave em: https://console.groq.com/
        """)
        st.stop()

    # Inicializa o chain
    if "chat_chain" not in st.session_state:
        st.session_state.chat_chain = create_chat_chain(api_key)

    # Container do chat
    chat_container = st.container()

    with chat_container:
        display_messages()

    # Input do usuário
    user_prompt = st.chat_input("💬 Digite sua mensagem aqui...")

    if user_prompt:
        # Adiciona mensagem do usuário
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(user_prompt)

        # Gera resposta do assistente
        with st.chat_message("assistant", avatar="🦙"):
            with st.spinner("🤔 Pensando..."):
                try:
                    chat_history = get_chat_history()
                    response = st.session_state.chat_chain.invoke({
                        "chat_history": chat_history,
                        "question": user_prompt
                    })
                    ai_response = response.content
                    st.markdown(ai_response)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": ai_response
                    })
                except Exception as e:
                    error_msg = f"❌ Erro ao processar sua mensagem: {str(e)}"
                    st.error(error_msg)


if __name__ == "__main__":
    main()
