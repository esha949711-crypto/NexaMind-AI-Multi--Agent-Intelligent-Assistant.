# ✦ NexaMind AI
### Multi-Agent Intelligent Assistant

**One intelligent workspace. Five specialized AI capabilities.**

NexaMind AI is an OpenAI-powered Streamlit assistant with automatic specialist routing and manual specialist selection. It provides a unified chat interface for research, programming, writing, mathematics, and general assistance.

## Features
- Automatic routing to the most suitable specialist using an OpenAI model.
- Manual selection of any of the five specialists.
- OpenAI model selection (availability depends on the API project).
- Conversation context maintained during the active Streamlit session.
- Adjustable response creativity.
- Responsive dark interface with custom styling.
- Friendly handling for missing credentials, authentication errors, quota/rate limits, unavailable models, and connection failures.
- API credentials read from Streamlit Secrets or an environment variable.

## Specialists
| Specialist | Focus |
|---|---|
| Research Specialist | Explanations, summaries, research planning |
| Code Architect | Programming, software design, debugging |
| Creative Writer | Emails, reports, documentation, content |
| Math & Analysis | Calculations, statistics, step-by-step solutions |
| General Assistant | Everyday questions, learning, planning |

## Project structure
```
.
├── streamlit_app.py
├── agents.py
├── styles.py
├── requirements.txt
├── README.md
├── .gitignore
└── .streamlit/
    ├── config.toml
    └── secrets.toml.example
```

## Requirements
- Python 3.10 or newer
- An OpenAI API key from an API project with billing/usage enabled
- Internet access to reach the OpenAI API

> A ChatGPT subscription does not include OpenAI API credits. API usage and billing are managed separately. A valid key alone cannot prevent HTTP 429 quota errors if the API project has no available credits or has reached its limits.

## Run locally
1. Clone the repository and enter its folder:
   ```bash
   git clone https://github.com/esha949711-crypto/NexaMind-AI-Multi--Agent-Intelligent-Assistant..git
   cd NexaMind-AI-Multi--Agent-Intelligent-Assistant.
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # macOS/Linux:
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create `.streamlit/secrets.toml` using the example:
   ```toml
   OPENAI_API_KEY = "your-openai-api-key"
   ```
   Alternatively, set the `OPENAI_API_KEY` environment variable.
5. Start the application:
   ```bash
   streamlit run streamlit_app.py
   ```

## Deploy on Streamlit Community Cloud
1. Select this GitHub repository and the `main` branch.
2. Set the main file path to `streamlit_app.py`.
3. In **App settings → Secrets**, add:
   ```toml
   OPENAI_API_KEY = "your-openai-api-key"
   ```
4. Deploy or reboot the app after saving the secret.

Do not upload your real API key to GitHub. The repository ignores `.streamlit/secrets.toml`.

## Troubleshooting
| Message | What to check |
|---|---|
| API key missing | Add `OPENAI_API_KEY` to Streamlit Secrets or environment |
| HTTP 401 | Confirm the key is valid and belongs to the intended API project |
| HTTP 429 | Check billing, credits, project usage limits, and rate limits |
| HTTP 404 / model not found | Select a model enabled for your API project |
| Connection error | Check internet access and retry |

The app reports API failures clearly, but cannot override OpenAI account permissions, billing, quotas, or service availability.

## Architecture
1. Streamlit collects the user's message.
2. Automatic mode asks the selected OpenAI model to choose one specialist; manual mode uses the chosen specialist directly.
3. The specialist system prompt and recent chat turns are sent to the OpenAI Chat Completions API.
4. The response is displayed and stored in Streamlit session state.

## Scope and limitations
This is a specialist-routed conversational application. It is not an autonomous agent swarm: specialists do not independently communicate, execute external tools, browse the web, or run background tasks. Conversation history is session-scoped and is not permanently stored in a database.

## Security
- Keep API keys in Streamlit Secrets or environment variables.
- Never commit `.streamlit/secrets.toml`, `.env`, or credentials.
- Do not share your API key in screenshots or chat messages.
- Monitor API usage and configure project spending limits.

## Project information
| Item | Value |
|---|---|
| Name | NexaMind AI |
| Category | Artificial Intelligence |
| Interface | Streamlit |
| Language | Python |
| LLM provider | OpenAI |
| Version | 2.0.0 |

**NexaMind AI — Think Bigger. Build Smarter.**
