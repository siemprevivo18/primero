from typing import List, Dict, Any
import streamlit as st


def ensure_state() -> None:
    if "messages" not in st.session_state:
        st.session_state["messages"] = []  # List[Dict[str, Any]] with keys: role, content
    if "model" not in st.session_state:
        st.session_state["model"] = "gemini-2.5-flash"
    if "temperature" not in st.session_state:
        st.session_state["temperature"] = 0.7
    if "top_p" not in st.session_state:
        st.session_state["top_p"] = 0.9
    if "system_prompt" not in st.session_state:
        st.session_state["system_prompt"] = "You are a helpful assistant."


def reset_chat() -> None:
    st.session_state["messages"] = []


def add_message(role: str, content: str) -> None:
    st.session_state["messages"].append({"role": role, "content": content})


def get_history() -> List[Dict[str, Any]]:
    return st.session_state.get("messages", [])
