"""NexaMind AI — Streamlit multi-specialist assistant."""
import os
import streamlit as st
from openai import OpenAI, APIConnectionError, APIStatusError, AuthenticationError, RateLimitError, NotFoundError
from agents import AGENTS, route_to_agent, run_agent
from styles import load_css

st.set_page_config(page_title="NexaMind AI | Intelligent Workspace", page_icon="✦", layout="wide", initial_sidebar_state="expanded")
load_css()

APP_VERSION = "2.0.0"
MODELS = ["gpt-4o-mini", "gpt-4o", "gpt-4.1-mini"]
AGENT_OPTIONS = {
    "Automatic routing": "auto",
    "Research specialist": "research",
    "Code architect": "coding",
    "Creative writer": "writing",
    "Math & analysis": "math",
    "General assistant": "general",
}

def get_api_key():
    """Read credentials from Streamlit Secrets first, then environment."""
    try:
        value = st.secrets.get("OPENAI_API_KEY", "")
        if value:
            return str(value).strip()
    except (FileNotFoundError, RuntimeError):
        pass
    return os.getenv("OPENAI_API_KEY", "").strip()

def init_state():
    defaults = {
        "messages": [],
        "active_agent": "auto",
        "selected_model": MODELS[0],
        "temperature": 0.4,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def friendly_error(error):
    """Convert common OpenAI failures into actionable, safe messages."""
    if isinstance(error, AuthenticationError):
        return "The OpenAI API key was rejected. Check that OPENAI_API_KEY is correct and belongs to an active API project."
    if isinstance(error, RateLimitError):
        return "OpenAI returned a rate-limit or quota error (HTTP 429). Check API billing, available credits, project limits, and rate limits. Retrying repeatedly will not fix an exhausted quota."
    if isinstance(error, NotFoundError):
        return "The selected model or endpoint was not found. Choose another model that is enabled for your OpenAI API project."
    if isinstance(error, APIConnectionError):
        return "Could not connect to OpenAI. Check your internet connection and try again."
    if isinstance(error, APIStatusError):
        return f"OpenAI API request failed (HTTP {error.status_code}). Check your API project settings and try again."
    return f"Something went wrong ({type(error).__name__}). Please try again. If it continues, check the Streamlit logs."

init_state()
api_key = get_api_key()

with st.sidebar:
    st.markdown('<div class="brand-mark">✦</div><div class="brand-name">NexaMind <span>AI</span></div><div class="brand-caption">MULTI-SPECIALIST INTELLIGENT WORKSPACE</div>', unsafe_allow_html=True)
    st.divider()
    st.markdown("### Control center")
    labels = list(AGENT_OPTIONS.keys())
    current_label = next((label for label, key in AGENT_OPTIONS.items() if key == st.session_state.active_agent), labels[0])
    selected_label = st.selectbox("AI specialist", labels, index=labels.index(current_label))
    st.session_state.active_agent = AGENT_OPTIONS[selected_label]
    st.markdown("### Model settings")
    st.selectbox("OpenAI model", MODELS, key="selected_model", help="Model availability depends on your OpenAI API project.")
    st.slider("Creativity", 0.0, 1.0, key="temperature", step=0.1)
    st.divider()
    if st.button("＋ New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.caption(f"NEXAMIND AI · v{APP_VERSION}")
    st.caption("API key: configured" if api_key else "API key: not configured")

st.markdown("""
<div class="hero">
  <div class="eyebrow">✦ YOUR INTELLIGENT WORKSPACE</div>
  <h1>Think Bigger.<br><span>Build Smarter.</span></h1>
  <p>One workspace. Five focused AI specialists. Research ideas, develop software, write with clarity, and work through mathematical problems.</p>
  <div class="hero-tags"><span>✦ Smart specialist routing</span><span>◈ OpenAI powered</span><span>⌁ Context-aware chat</span></div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-kicker">YOUR SPECIALIST TEAM</div>', unsafe_allow_html=True)
cards = [
    ("⌕", "Research specialist", "Explore topics and explain ideas"),
    ("⌘", "Code architect", "Build, review and debug software"),
    ("✎", "Creative writer", "Create polished written content"),
    ("∑", "Math & analysis", "Solve and explain calculations"),
    ("✦", "General assistant", "Everyday help and learning"),
]
cols = st.columns(5)
for col, (symbol, name, description) in zip(cols, cards):
    with col:
        st.markdown(f'<div class="agent-card"><div class="agent-icon">{symbol}</div><div class="agent-title">{name}</div><div class="agent-desc">{description}</div></div>', unsafe_allow_html=True)

st.markdown('<div class="chat-heading"><div class="section-kicker">INTELLIGENT CONVERSATION</div><h2>What would you like to work on?</h2></div>', unsafe_allow_html=True)

if not api_key:
    st.warning("OpenAI API key is not configured. Add OPENAI_API_KEY to Streamlit Community Cloud → App settings → Secrets, or to .streamlit/secrets.toml for local development.")
else:
    st.success("OpenAI API key detected. The key is kept server-side and is never displayed.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("agent"):
            st.caption(f"✦ {message['agent']}")
        st.markdown(message["content"])

prompt = st.chat_input("Message NexaMind AI…", disabled=not bool(api_key))
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    try:
        client = OpenAI(api_key=api_key, timeout=45.0, max_retries=1)
        with st.chat_message("assistant"):
            status = st.empty()
            if st.session_state.active_agent == "auto":
                status.info("✦ Selecting the best specialist…")
                agent_key = route_to_agent(
                    client,
                    prompt,
                    st.session_state.selected_model,
                    history=st.session_state.messages[:-1],
                )
            else:
                agent_key = st.session_state.active_agent
            agent = AGENTS.get(agent_key, AGENTS["general"])
            status.info(f"✦ {agent['name']} is preparing your answer…")
            answer = run_agent(
                client=client,
                agent=agent,
                history=st.session_state.messages[-20:],
                model=st.session_state.selected_model,
                temperature=st.session_state.temperature,
            )
            status.empty()
            st.caption(f"✦ {agent['name']}")
            st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer, "agent": agent["name"]})
    except (AuthenticationError, RateLimitError, NotFoundError, APIConnectionError, APIStatusError) as error:
        message = friendly_error(error)
        st.error(message)
        st.session_state.messages.append({"role": "assistant", "content": message, "agent": "System"})
    except Exception as error:
        message = friendly_error(error)
        st.error(message)
        st.session_state.messages.append({"role": "assistant", "content": message, "agent": "System"})

st.markdown('<div class="bottom-caption">NEXAMIND AI · MULTI-SPECIALIST INTELLIGENT ASSISTANT<br><br>Built with Python · Streamlit · OpenAI</div>', unsafe_allow_html=True)
