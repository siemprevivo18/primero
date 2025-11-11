import os
from typing import Optional, Tuple, List, Dict, Any

import streamlit as st
from dotenv import load_dotenv


def load_env_once() -> None:
    """Load environment variables from .env only once per session."""
    if not st.session_state.get("_env_loaded", False):
        load_dotenv(override=False)
        st.session_state["_env_loaded"] = True


def get_api_key() -> Optional[str]:
    """Fetch GEMINI_API_KEY from Streamlit secrets or environment variables.

    Order:
    1) st.secrets["GEMINI_API_KEY"] if available
    2) os.environ["GEMINI_API_KEY"]
    3) st.session_state["api_key_input"] (user-entered)
    """
    # Prefer secrets in deployment
    key = None
    try:
        key = st.secrets.get("GEMINI_API_KEY")  # type: ignore[attr-defined]
    except Exception:
        key = None

    if not key:
        key = os.environ.get("GEMINI_API_KEY")

    if not key:
        key = st.session_state.get("api_key_input")

    return key


def prune_history(messages: List[Dict[str, Any]], max_chars: int = 16000) -> List[Dict[str, Any]]:
    """Simple context window management by total character budget."""
    total = 0
    pruned = []
    for msg in reversed(messages):
        content = msg.get("content", "")
        add = len(content)
        if total + add > max_chars:
            break
        pruned.append(msg)
        total += add
    return list(reversed(pruned))
