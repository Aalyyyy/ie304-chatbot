"""
IE 304 Project 1 - METU-IE Summer Practice Intelligent Chatbot
Streamlit application — supports Anthropic (Claude), Groq, and Google AI Studio (Gemini).
"""

import os
import streamlit as st
from scraper import load_or_scrape, chunk_pages
from rag import generate_response, is_out_of_scope

# ── Page configuration ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="METU-IE Summer Practice Assistant",
    page_icon="🎓",
    layout="centered",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    .main-header { text-align: center; padding: 1rem 0; }
    .stChatMessage { border-radius: 10px; margin-bottom: 0.5rem; }
    .disclaimer { font-size: 0.8rem; color: #888; text-align: center; padding: 0.5rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="main-header">
        <h1>🎓 METU-IE Summer Practice Assistant</h1>
        <p>Ask me anything about IE 300 / IE 400 Summer Practice!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Provider config ────────────────────────────────────────────────────────────
PROVIDERS = {
    "Anthropic (Claude)": {
        "key": "anthropic",
        "env": "ANTHROPIC_API_KEY",
        "secret": "ANTHROPIC_API_KEY",
        "help": "console.anthropic.com → API Keys → Create Key",
        "placeholder": "sk-ant-...",
    },
    "Groq (LLaMA 3 — Ücretsiz)": {
        "key": "groq",
        "env": "GROQ_API_KEY",
        "secret": "GROQ_API_KEY",
        "help": "console.groq.com → API Keys → Create API Key",
        "placeholder": "gsk_...",
    },
    "Google AI Studio (Gemini — Ücretsiz)": {
        "key": "gemini",
        "env": "GOOGLE_API_KEY",
        "secret": "GOOGLE_API_KEY",
        "help": "aistudio.google.com → Get API key",
        "placeholder": "AIza...",
    },
}

# Load any key saved in Streamlit secrets (for cloud deployment)
try:
    for cfg in PROVIDERS.values():
        if cfg["secret"] in st.secrets:
            os.environ[cfg["env"]] = st.secrets[cfg["secret"]]
except Exception:
    pass

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")

    provider_label = st.selectbox(
        "LLM Provider",
        list(PROVIDERS.keys()),
        index=0,
    )
    provider_cfg = PROVIDERS[provider_label]
    provider_key = provider_cfg["key"]

    api_key = st.text_input(
        "API Key",
        value=os.environ.get(provider_cfg["env"], ""),
        type="password",
        help=provider_cfg["help"],
        placeholder=provider_cfg["placeholder"],
    )
    if api_key:
        os.environ[provider_cfg["env"]] = api_key

    st.markdown("---")
    refresh_data = st.button("🔄 Refresh Website Data")

    st.markdown("---")
    st.markdown("**ℹ️ About**")
    st.markdown(
        "RAG-based chatbot for METU-IE Summer Practice. "
        "Sources: [sp-ie.metu.edu.tr](https://sp-ie.metu.edu.tr/en) + custom FAQ."
    )

    st.markdown("---")
    st.markdown("**💬 Sample Questions**")
    sample_questions = [
        "What are the requirements for IE 300?",
        "How do I apply for summer practice?",
        "What documents do I need?",
        "Can I do my practice abroad?",
        "What companies are eligible for IE 400?",
    ]
    for q in sample_questions:
        if st.button(q, key=f"sample_{q[:20]}"):
            st.session_state["pending_question"] = q

    if st.button("🗑️ Clear Chat"):
        st.session_state["messages"] = []
        st.session_state["conversation_history"] = []
        st.rerun()

# ── Load knowledge base ────────────────────────────────────────────────────────
@st.cache_resource(show_spinner="Loading knowledge base...")
def load_knowledge_base():
    pages = load_or_scrape()
    return chunk_pages(pages)


if refresh_data:
    st.cache_resource.clear()
    st.success("Cache cleared. Reloading...")
    st.rerun()

chunks = load_knowledge_base()

# ── Session state ──────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "conversation_history" not in st.session_state:
    st.session_state["conversation_history"] = []

# ── Display chat history ───────────────────────────────────────────────────────
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

pending = st.session_state.pop("pending_question", None)
user_input = st.chat_input("Ask about METU-IE Summer Practice...") or pending

if user_input:
    active_key = os.environ.get(provider_cfg["env"], "")
    if not active_key:
        st.warning(
            f"Lütfen sol panelden **{provider_label}** için API key gir. "
            f"Nereden alınır: `{provider_cfg['help']}`"
        )
    else:
        st.session_state["messages"].append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Searching knowledge base..."):
                if is_out_of_scope(user_input):
                    response = (
                        "I'm specialized in METU-IE Summer Practice (IE 300/IE 400) topics. "
                        "Your question seems to be outside this scope. For Summer Practice "
                        "related questions, I'm happy to help!"
                    )
                else:
                    response = generate_response(
                        query=user_input,
                        chunks=chunks,
                        conversation_history=st.session_state["conversation_history"],
                        provider=provider_key,
                        api_key=active_key,
                    )
            st.markdown(response)

        st.session_state["messages"].append({"role": "assistant", "content": response})
        st.session_state["conversation_history"].append(
            {"role": "user", "content": user_input}
        )
        st.session_state["conversation_history"].append(
            {"role": "assistant", "content": response}
        )
        if len(st.session_state["conversation_history"]) > 12:
            st.session_state["conversation_history"] = \
                st.session_state["conversation_history"][-12:]

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="disclaimer">
        Based on <a href="https://sp-ie.metu.edu.tr/en" target="_blank">sp-ie.metu.edu.tr</a>.
        Always verify deadlines on the official website. | IE 304 Project 1 — METU IE
    </div>
    """,
    unsafe_allow_html=True,
)
