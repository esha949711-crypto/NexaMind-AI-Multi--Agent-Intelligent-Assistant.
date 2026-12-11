# ✦ NexaMind AI
### Multi-Agent Intelligent Assistant

**One intelligent workspace. Multiple specialized AI capabilities.**

NexaMind AI is an OpenAI-powered multi-agent assistant designed to simplify complex tasks through specialized AI roles. It provides a unified conversational workspace where users can interact with different AI specialists for research, software development, creative writing, mathematics, and general assistance.

Instead of relying on one general-purpose conversational experience, NexaMind AI uses an intelligent routing mechanism to identify the most appropriate specialist for each request. Users can also manually select their preferred specialist and choose an available OpenAI model.

---

## 🌟 Project Overview

NexaMind AI combines Large Language Models (LLMs), specialist prompting, automatic request classification, and an interactive Streamlit interface into one intelligent application.

The system provides two interaction modes:

- **Automatic Mode:** An AI router analyzes the user's request and selects the most suitable specialist.
- **Manual Mode:** Users directly choose the specialist they want to interact with.

Each specialist has its own role, responsibilities, and system instructions, allowing the application to provide task-oriented responses.

### Project Goals

- Build an intelligent assistant with multiple specialized AI capabilities.
- Improve task handling through automatic specialist selection.
- Integrate OpenAI language models into a conversational application.
- Provide a professional and user-friendly interface.
- Maintain conversation context during an active session.
- Allow users to configure their preferred model and creativity level.

---

## ✨ Core Features

| Feature | Description |
|---|---|
| Multi-Agent Architecture | Specialized AI roles for different tasks |
| Automatic Agent Routing | Routes requests to an appropriate specialist |
| Manual Agent Selection | Allows users to select a specialist |
| OpenAI Model Selection | Choose from configured model options |
| Intelligent Conversations | Context-aware conversational responses |
| Research Assistance | Explanations, summaries, and research support |
| Coding Assistance | Programming, debugging, and code development |
| Creative Writing | Content creation and professional writing |
| Mathematical Analysis | Calculations and mathematical explanations |
| General Assistance | Everyday questions and problem-solving |
| Creativity Control | Adjustable response creativity |
| Conversation Management | Maintains and clears chat history |
| Custom UI | Premium dark interface with custom CSS |
| API Error Handling | Handles common authentication and quota errors |

---

## 🧠 Meet the AI Specialists

NexaMind AI includes five specialized AI roles.

### 1. Research Specialist
**Purpose:** Research and knowledge assistance.

Capabilities:
- Explain complex subjects.
- Summarize provided information.
- Organize research topics.
- Compare concepts and approaches.
- Provide structured educational explanations.

### 2. Code Architect
**Purpose:** Software development and programming assistance.

Capabilities:
- Generate Python and other programming code.
- Debug programming errors.
- Explain technical concepts.
- Suggest software architectures.
- Recommend project structures.
- Improve code readability and maintainability.

### 3. Creative Writer
**Purpose:** Professional and creative communication.

Capabilities:
- Draft emails and reports.
- Create professional documentation.
- Improve grammar and writing quality.
- Generate content ideas.
- Adapt content to different audiences.

### 4. Math & Analysis Specialist
**Purpose:** Mathematical reasoning and analytical assistance.

Capabilities:
- Solve mathematical problems.
- Explain formulas step by step.
- Perform calculations.
- Explain statistical concepts.
- Analyze numerical information.

### 5. General Assistant
**Purpose:** General-purpose AI assistance.

Capabilities:
- Answer everyday questions.
- Explain concepts.
- Support learning.
- Help organize tasks.
- Provide practical suggestions.

---

## ⚙️ How NexaMind AI Works

The application follows a multi-stage processing workflow.

1. **User Input:** The user submits a question through the Streamlit chat interface.
2. **Agent Selection:** The application checks whether automatic or manual specialist selection is enabled.
3. **Request Routing:** In automatic mode, the routing component uses an OpenAI model to classify the request.
4. **Specialist Processing:** The selected specialist receives the conversation context and its specific system instructions.
5. **LLM Processing:** The selected OpenAI model generates the response.
6. **Response Display:** The generated response is displayed in the conversational interface.
7. **Conversation Storage:** The application stores messages in Streamlit session state.

### Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C{Agent Selection Mode}

    C -->|Automatic| D[AI Agent Router]
    C -->|Manual| E[Selected Specialist]

    D --> E

    E --> F[Specialist System Prompt]
    F --> G[Conversation Context]
    G --> H[Selected OpenAI Model]
    H --> I[Generated Response]
    I --> J[Chat Interface]
    J --> K[Session Conversation History]
```

---

## 🏗️ System Architecture

The project uses a modular architecture to separate the user interface, agent intelligence, styling, and application configuration.

```text
NexaMind_AI/
│
├── streamlit_app.py
│
├── agents.py
│
├── styles.py
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
├── .streamlit/
│   ├── secrets.toml
│   └── secrets.toml.example
│
└── assets/
    └── logo.png
```

### Component Responsibilities

| File | Responsibility |
|---|---|
| `streamlit_app.py` | Main application, chat interface, model selection, and session management |
| `agents.py` | Specialist definitions, automatic routing, and LLM response generation |
| `styles.py` | Custom CSS, typography, colors, cards, and interface styling |
| `requirements.txt` | Python package dependencies |
| `README.md` | Project documentation |
| `.gitignore` | Excludes private and unnecessary files |
| `.streamlit/secrets.toml` | Secure OpenAI API configuration |
| `assets/` | Optional project images and logo |

---

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and interactive UI |
| OpenAI API | Large Language Model integration |
| OpenAI Chat Completions | Agent routing and response generation |
| HTML | Interface markup |
| CSS | Custom frontend styling |
| Git & GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

---

## 🔄 Model Configuration

NexaMind AI allows users to select an OpenAI model from the application's model selector.

The initial configuration includes:

- `gpt-4o-mini`
- `gpt-4o`
- `gpt-4.1-mini`

Model access depends on the OpenAI API project, account permissions, and model availability.

The selected model is passed to both the routing and specialist response-generation functions.

**Note:** These are predefined model choices, not a live catalogue of every model available to an API account.

---

## 💻 Installation and Setup

Follow these steps to run NexaMind AI locally.

### Step 1 — Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2 — Navigate to the Project

```bash
cd NexaMind_AI
```

### Step 3 — Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

Activate on macOS or Linux:

```bash
source venv/bin/activate
```

### Step 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5 — Configure the OpenAI API Key

Create the following file:

```text
.streamlit/secrets.toml
```

Add your API key:

```toml
OPENAI_API_KEY = "your-openai-api-key"
```

Replace the placeholder with your own API key.

Never publish your actual API key or upload `secrets.toml` to GitHub.

### Step 6 — Run the Application

```bash
streamlit run streamlit_app.py
```

The application will start locally and Streamlit will provide its browser address.

---

## ☁️ Deployment on Streamlit Community Cloud

NexaMind AI can be deployed using Streamlit Community Cloud.

1. Push the project files to a GitHub repository.
2. Open Streamlit Community Cloud.
3. Connect your GitHub account.
4. Select the NexaMind AI repository.
5. Choose `streamlit_app.py` as the main application file.
6. Open the application's Secrets settings.
7. Add your OpenAI API key:

```toml
OPENAI_API_KEY = "your-openai-api-key"
```

8. Deploy the application.

After successful deployment, Streamlit will provide a public application URL.

---

## 🔐 Security and Privacy

Security is important when working with external AI APIs.

NexaMind AI follows these configuration practices:

- Store API credentials in Streamlit Secrets.
- Exclude private configuration files from Git.
- Avoid exposing API keys in application code.
- Never commit `.env` or `secrets.toml`.
- Monitor API usage and billing.
- Keep dependencies updated.

**API Billing:** OpenAI API usage is billed separately from a ChatGPT subscription. Charges depend on model and token usage.

**Conversation Storage:** The current implementation stores conversation history in Streamlit session state. It does not provide permanent database storage.

---

## ⚠️ Current Scope and Limitations

NexaMind AI currently implements specialist-based LLM interactions with automatic request routing.

The current version does not include:

- Autonomous multi-agent collaboration.
- Independent agent-to-agent communication.
- External tool execution.
- Web browsing or live research retrieval.
- Retrieval-Augmented Generation (RAG).
- Long-term database-backed memory.
- User authentication and account management.
- Background task execution.

The automatic router and selected specialist use OpenAI API calls. Automatic routing can require an additional model request for each user message.

These capabilities can be considered for future development.

---

## 🚀 Future Enhancements

Potential improvements include:

- Advanced autonomous agent orchestration.
- Agent-to-agent collaboration.
- Tool calling and external integrations.
- Web search and research retrieval.
- RAG-based document intelligence.
- Persistent conversation memory.
- User authentication.
- File upload and document analysis.
- Conversation export.
- Usage monitoring and analytics.
- Agent performance evaluation.

---

## 🎯 Project Outcome

NexaMind AI demonstrates how Large Language Models can be integrated into a modular, specialist-based conversational application.

By combining automatic routing, specialized system instructions, model selection, and a unified interface, the project provides a foundation for developing more advanced intelligent assistant systems.

---

## 👩‍💻 Project Information

| Detail | Information |
|---|---|
| Project Name | NexaMind AI |
| Project Category | Artificial Intelligence |
| Project Type | Multi-Agent Intelligent Assistant |
| Programming Language | Python |
| LLM Provider | OpenAI |
| Framework | Streamlit |
| Architecture | Specialist-Based LLM Routing |
| Version | 1.0.0 |

---

### ✦ NexaMind AI
**Think Bigger. Build Smarter.**

*An intelligent workspace for research, development, creativity, and problem-solving.*

Built with Python, Streamlit, and OpenAI.
