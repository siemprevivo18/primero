from typing import List, Dict, Any
import streamlit as st


def sidebar_controls():
    with st.sidebar:
        st.header("Settings")
        st.session_state["api_key_input"] = st.text_input(
            "Gemini API Key",
            type="password",
            placeholder="Enter GEMINI_API_KEY or set in .env / Secrets",
            help="You can set GEMINI_API_KEY in a .env file or Streamlit Secrets for deployment.",
            value=st.session_state.get("api_key_input", ""),
        )
        model_options = [
            "gemini-2.5-flash",
            "gemini-2.5-pro",
            "gemini-1.5-flash",
            "gemini-1.5-pro",
        ]
        current_model = st.session_state.get("model", model_options[0])
        try:
            current_index = model_options.index(current_model)
        except ValueError:
            current_index = 0
        st.session_state["model"] = st.selectbox(
            "Model",
            options=model_options,
            index=current_index,
        )
        st.session_state["temperature"] = st.slider("Temperature", 0.0, 2.0, st.session_state.get("temperature", 0.7), 0.1)
        st.session_state["top_p"] = st.slider("Top P", 0.0, 1.0, st.session_state.get("top_p", 0.9), 0.05)
        st.session_state["system_prompt"] = st.text_area(
            "System Prompt",
            value=st.session_state.get("system_prompt", "You are a helpful assistant."),
            height=120,
        )
        st.divider()
        st.caption("Clear history will reset messages for this session only.")


def render_chat(messages: List[Dict[str, Any]]) -> None:
    for msg in messages:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        with st.chat_message("assistant" if role == "assistant" else "user"):
            st.markdown(content)
