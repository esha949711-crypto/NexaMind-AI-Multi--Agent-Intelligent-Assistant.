
# ✦ NexaMind AI
### Multi-Agent Intelligent Assistant

NexaMind AI is an intelligent multi-agent assistant powered by OpenAI.
It uses specialized AI roles to handle research, programming,
creative writing, mathematics, and general-purpose questions.

Users can select an AI specialist or use automatic routing
to choose the most suitable specialist for their requests.

---

## 🚀 Key Features

- Multi-agent specialist architecture
- Automatic AI agent routing
- Research and knowledge assistance
- Programming and debugging support
- Creative writing assistance
- Mathematical problem solving
- OpenAI model selection
- Adjustable creativity settings
- Interactive chat interface
- Conversation history
- New conversation controls
- Responsive dark-themed interface
- Secure API key configuration

---

## 🧠 AI Specialists

| Specialist | Responsibility |
|---|---|
| Research Specialist | Research and explanations |
| Code Architect | Programming and debugging |
| Creative Writer | Writing and documentation |
| Math & Analysis Specialist | Calculations and analysis |
| General Assistant | General-purpose assistance |

---

## 🏗️ Project Architecture

```text
NexaMind_AI/
│
├── streamlit_app.py
├── agents.py
├── styles.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── .streamlit/
│   ├── secrets.toml
│   └── secrets.toml.example
│
└── assets/
    └── logo.png
```

### Main Components

**streamlit_app.py**
Main Streamlit application and user interface.

**agents.py**
Specialist definitions, automatic routing, and response generation.

**styles.py**
Custom CSS styling and interface design.

**requirements.txt**
Python dependencies.

**.streamlit/secrets.toml**
Private OpenAI API configuration.

---

## ⚙️ Technology Stack

- Python
- Streamlit
- OpenAI API
- HTML
- CSS

---

## 💻 Installation

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project

```bash
cd NexaMind_AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 OpenAI API Configuration

Create this file:

```text
.streamlit/secrets.toml
```

Add your API key:

```toml
OPENAI_API_KEY = "your-openai-api-key"
```

Replace the placeholder with your own API key.

Never upload your actual API key to GitHub.

Your ChatGPT subscription and OpenAI API billing are separate.

---

## ▶️ Run the Application

Start NexaMind AI using:

```bash
streamlit run streamlit_app.py
```

The application will open in your browser.

---

## ☁️ Deployment on Streamlit Community Cloud

1. Upload your project to GitHub.
2. Open Streamlit Community Cloud.
3. Connect your GitHub account.
4. Select your NexaMind AI repository.
5. Set the main application file to:

   `streamlit_app.py`

6. Open Advanced Settings / Secrets.
7. Add your OpenAI API key:

```toml
OPENAI_API_KEY = "your-openai-api-key"
```

8. Deploy your application.

---

## 🔒 Security

- Store API credentials in Streamlit Secrets.
- Never commit secrets.toml.
- Never expose API keys in frontend code.
- Monitor API usage and billing.
- Keep dependencies updated.

---

## ⚠️ Important Notes

- OpenAI API access is required.
- API usage may incur separate charges.
- Model availability depends on your API account.
- Automatic routing uses an additional model request.
- The application uses specialist prompting and routing;
  it is not an autonomous tool-executing agent framework.

---

## 🎯 Project Objective

The objective of NexaMind AI is to provide one intelligent
workspace where users can interact with specialized AI roles
through a unified conversational interface.

---

## 👩‍💻 Project

**Project Name:** NexaMind AI

**Category:** Artificial Intelligence / Multi-Agent Assistant

**Interface:** Streamlit

**LLM Provider:** OpenAI

**Version:** 1.0.0

---

### Built with Python and OpenAI
