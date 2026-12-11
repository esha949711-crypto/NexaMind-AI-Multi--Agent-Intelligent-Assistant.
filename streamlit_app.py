
import os
import streamlit as st
from openai import OpenAI

from agents import AGENTS, route_to_agent, run_agent
from styles import load_css


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="NexaMind AI | Intelligent Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()


# ==========================================
# 2. APPLICATION SETTINGS
# ==========================================

APP_NAME = "NexaMind AI"
APP_VERSION = "1.0.0"

# These are selectable Chat Completions model IDs.
# Actual access depends on your OpenAI API project.

OPENAI_MODELS = [
    "gpt-4o-mini",
    "gpt-4o",
    "gpt-4.1-mini"
]


# ==========================================
# 3. API KEY MANAGEMENT
# ==========================================

def get_api_key():

    try:
        key = st.secrets.get("OPENAI_API_KEY", "")
        if key:
            return key
    except Exception:
        pass

    return os.getenv("OPENAI_API_KEY", "")


api_key = get_api_key()


# ==========================================
# 4. SESSION STATE
# ==========================================

def initialize_session():

    defaults = {
        "messages": [],
        "active_agent": "auto",
        "model": "gpt-4o-mini",
        "temperature": 0.5
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


initialize_session()


# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="brand-mark">✦</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-name">NexaMind <span>AI</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-caption">'
        'MULTI-AGENT INTELLIGENT ASSISTANT'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Control Center")

    # Specialist selection

    agent_modes = {
        "Automatic Routing": "auto",
        "Research Specialist": "research",
        "Coding Specialist": "coding",
        "Writing Specialist": "writing",
        "Math & Analysis Specialist": "math",
        "General Assistant": "general"
    }

    mode_names = list(agent_modes.keys())

    current_mode = next(
        (
            name for name, value in agent_modes.items()
            if value == st.session_state.active_agent
        ),
        "Automatic Routing"
    )

    selected_mode = st.selectbox(
        "Choose AI Specialist",
        options=mode_names,
        index=mode_names.index(current_mode),
        key="agent_selector"
    )

    st.session_state.active_agent = agent_modes[selected_mode]

    st.divider()

    # OpenAI model selection

    st.markdown("### Model Configuration")

    st.session_state.model = st.selectbox(
        "Choose OpenAI Model",
        options=OPENAI_MODELS,
        index=OPENAI_MODELS.index(st.session_state.model)
        if st.session_state.model in OPENAI_MODELS else 0,
        key="model_selector"
    )

    st.caption(
        "Your selected model will be used "
        "for routing and response generation."
    )

    # Creativity setting

    st.session_state.temperature = st.slider(
        "Creativity Level",
        min_value=0.0,
        max_value=1.0,
        value=st.session_state.temperature,
        step=0.1
    )

    st.divider()

    # Conversation controls

    st.markdown("### Workspace")

    if st.button(
        "＋ New Conversation",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()

    st.markdown(
        """
        <div class="sidebar-note">
            ✦ Intelligent Collaboration<br><br>
            Research · Coding · Writing · Analysis
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="sidebar-footer">
            {APP_NAME.upper()} · VERSION {APP_VERSION}
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 6. HERO SECTION
# ==========================================

st.markdown(
    """
    <div class="hero">

        <div class="eyebrow">
            ✦ YOUR INTELLIGENT WORKSPACE
        </div>

        <h1>
            Think Bigger.<br>
            <span>Build Smarter.</span>
        </h1>

        <p>
            Meet your intelligent team of AI specialists.
            Research ideas, develop code, create content,
            and solve complex problems in one workspace.
        </p>

        <div class="hero-tags">
            <span>✦ Multi-Agent Intelligence</span>
            <span>◈ OpenAI Powered</span>
            <span>⌁ Smart Conversations</span>
        </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 7. AI SPECIALIST CARDS
# ==========================================

st.markdown(
    '<div class="section-kicker">MEET YOUR AI SPECIALISTS</div>',
    unsafe_allow_html=True
)

agent_cards = [
    {
        "icon": "⌕",
        "name": "Research Specialist",
        "description": "Research and explanations"
    },
    {
        "icon": "⌘",
        "name": "Code Architect",
        "description": "Programming and debugging"
    },
    {
        "icon": "✎",
        "name": "Creative Writer",
        "description": "Writing and communication"
    },
    {
        "icon": "∑",
        "name": "Data Analyst",
        "description": "Mathematics and reasoning"
    }
]

columns = st.columns(4)

for column, agent in zip(columns, agent_cards):

    with column:

        st.markdown(
            f"""
            <div class="agent-card">

                <div class="agent-icon">
                    {agent['icon']}
                </div>

                <div class="agent-title">
                    {agent['name']}
                </div>

                <div class="agent-desc">
                    {agent['description']}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================
# 8. CHAT SECTION
# ==========================================

st.markdown(
    """
    <div class="chat-heading">

        <div class="section-kicker">
            INTELLIGENT CONVERSATION
        </div>

        <h2>How can NexaMind help you today?</h2>

    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 9. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message.get("agent"):

            st.markdown(
                f"""
                <div class="agent-label">
                    ✦ {message['agent']}
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown(message["content"])


# ==========================================
# 10. API STATUS
# ==========================================

if not api_key:

    st.warning(
        "OpenAI API key is missing. Add OPENAI_API_KEY "
        "to Streamlit Secrets before starting a conversation."
    )


# ==========================================
# 11. CHAT INPUT
# ==========================================

user_prompt = st.chat_input(
    "Ask NexaMind anything..."
)


# ==========================================
# 12. AI RESPONSE GENERATION
# ==========================================

if user_prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    if not api_key:

        error_message = (
            "Please configure your OpenAI API key "
            "before using NexaMind AI."
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": error_message,
            "agent": "System"
        })

        st.rerun()

    else:

        try:

            client = OpenAI(api_key=api_key)

            with st.chat_message("assistant"):

                status = st.empty()

                # Automatic agent routing

                if st.session_state.active_agent == "auto":

                    status.info(
                        "✦ NexaMind is selecting the best specialist..."
                    )

                    selected_agent = route_to_agent(
                        client=client,
                        user_text=user_prompt,
                        model=st.session_state.model
                    )

                else:

                    selected_agent = st.session_state.active_agent

                # Get specialist configuration

                if selected_agent not in AGENTS:
                    selected_agent = "general"

                agent = AGENTS[selected_agent]

                status.info(
                    f"✦ {agent['name']} is preparing your response..."
                )

                # Conversation context

                history = st.session_state.messages[-12:]

                # Generate response using selected model

                answer = run_agent(
                    client=client,
                    agent=agent,
                    history=history,
                    model=st.session_state.model,
                    temperature=st.session_state.temperature
                )

                status.empty()

                st.markdown(
                    f"""
                    <div class="agent-label">
                        ✦ {agent['name']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.markdown(answer)

                # Save response

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "agent": agent["name"]
                })

        except Exception as error:

            error_message = str(error)

            if "429" in error_message:

                error_message = (
                    "OpenAI API quota or rate limit reached. "
                    "Check your API usage, billing and limits."
                )

            elif "401" in error_message:

                error_message = (
                    "Invalid OpenAI API key. "
                    "Please check your API credentials."
                )

            elif "404" in error_message:

                error_message = (
                    "The selected model or API endpoint "
                    "is unavailable. Check your model access."
                )

            st.error(error_message)

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message,
                "agent": "System"
            })


# ==========================================
# 13. FOOTER
# ==========================================

st.markdown(
    """
    <div class="bottom-caption">

        NEXAMIND AI · MULTI-AGENT INTELLIGENT ASSISTANT

        <br><br>

        Powered by OpenAI

    </div>
    """,
    unsafe_allow_html=True
)
