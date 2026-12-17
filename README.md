# StudyMate — Student Helper AI Agent

A friendly, web-based study assistant built with **Streamlit** and **LangChain (v1)**. It helps students ask questions, build study plans, and practice with quick quizzes through a clean and interactive interface.

The project uses a **Python backend (module-based, no FastAPI)** inside the Streamlit app, with **demo-mode memory** (no database). It is ready to deploy on **Streamlit Community Cloud**.

## What the App Does

StudyMate gives users three main spaces:

- **Ask StudyMate** — chat naturally and get clear, beginner-friendly answers
- **Study Planner** — create a structured study plan from a list of topics
- **Quick Quiz** — generate a multiple-choice question, answer it, and see a short explanation

The interface hides technical details and focuses on a simple student-friendly experience.

## Features

### User Interface

- Professional Streamlit dashboard with a friendly visual style
- Simple sidebar navigation
- Home overview with quick-start examples
- Conversational chat area with message history
- Study plan cards with time estimates and study tips
- Interactive quiz flow with answer checking and explanation
- Colorful gradients, glass-style cards, hover effects, and subtle animations

### Backend / Agent Capabilities

- Python backend organized in `src/` (service layer + agent layer)
- Tool-using conversational agent built with LangChain
- Short-term conversation memory for the current session (demo mode)
- Guardrails: every question and answer is checked before anything is shown
- Validated structured study plans using Pydantic
- Dedicated quiz generation flow for multiple-choice practice
- Environment-based configuration for local `.env` and Streamlit Secrets

## Demo Mode (Data Saving)

This project runs in **demo mode**:

- No database is used.
- Chat history is stored only in the current Streamlit session.
- Agent memory is in-memory only.
- Study plans and quiz results are not permanently saved.
- Refreshing/restarting the app clears session data.

## Project Structure

```text
Day 10/
├── app.py                       # Streamlit UI (frontend)
├── requirements.txt             # Python dependencies
├── test_guardrails.py           # Offline safety tests
├── .env.example                 # Safe local env template
├── .gitignore
├── README.md
├── .streamlit/
│   ├── config.toml              # Streamlit theme/config
│   └── secrets.toml.example     # Secrets template for deployment
└── src/
    ├── __init__.py
    ├── config.py                # Loads API key/model from .env or st.secrets
    ├── guardrails.py            # Safety rules and checks
    ├── agent.py                 # LLM, tools, agents, memory
    └── service.py               # Backend functions used by the UI
```

## Requirements

- Python 3.10+ recommended
- A Groq API key

## Local Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <your-project-folder>
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API key

Create a `.env` file in the project root. You can copy the structure from `.env.example`:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=openai/gpt-oss-20b
```

> Never commit your real `.env` file or API key to GitHub.

## Run the App Locally

```bash
streamlit run app.py
```

After running the command, open the local URL shown in the terminal (usually `http://localhost:8501`).

## Deploy on Streamlit Community Cloud

1. Push this project to GitHub (make sure `.env` and `.streamlit/secrets.toml` are not committed).
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/) and create a new app.
3. Select your repository, branch, and set the main file path to `app.py`.
4. In **App settings > Secrets**, add:

```toml
GROQ_API_KEY = "your_groq_api_key_here"
GROQ_MODEL = "openai/gpt-oss-20b"
```

5. Deploy the app.

The app reads settings from environment variables first, then from Streamlit Secrets.

## Run the Safety Tests

```bash
python test_guardrails.py
```

## How It Works

- `app.py` handles the Streamlit UI.
- `src/service.py` provides backend functions for chat, study plan, and quiz.
- `src/agent.py` creates the LLM, tools, guardrailed agent, planner, and quiz agent.
- `src/guardrails.py` blocks unsafe/unsupported requests and checks answers before display.
- `src/config.py` loads configuration from `.env` locally or Streamlit Secrets on deploy.

## Security

- Keep your API key private.
- Use `.env` locally and Streamlit Secrets in cloud deployment.
- Do not commit `.env` or `.streamlit/secrets.toml`.
- Commit `.env.example` and `.streamlit/secrets.toml.example` as safe templates.

## License

This project is created for educational purposes. Add a license if you plan to publish or share it publicly.
