import os

from dotenv import load_dotenv

load_dotenv()


def _get_secret(name: str, default=None):
    """Read from environment first, then Streamlit secrets (for cloud deploy)."""
    value = os.getenv(name)
    if value:
        return value

    try:
        import streamlit as st

        if name in st.secrets:
            return st.secrets[name]
    except Exception:
        pass

    return default


GROQ_API_KEY = _get_secret("GROQ_API_KEY")
MODEL_NAME = _get_secret("GROQ_MODEL", "openai/gpt-oss-20b")

# Make sure libraries that read os.environ (and guardrails leak checks) can see them.
if GROQ_API_KEY and not os.getenv("GROQ_API_KEY"):
    os.environ["GROQ_API_KEY"] = str(GROQ_API_KEY)
if MODEL_NAME and not os.getenv("GROQ_MODEL"):
    os.environ["GROQ_MODEL"] = str(MODEL_NAME)


def require_api_key() -> str:
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY not found. Add it to your .env file locally "
            "or to Streamlit Secrets when deployed."
        )
    return GROQ_API_KEY
