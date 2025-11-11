import streamlit as st
import os
import sys

# Ensure repo root is on sys.path when running as a script from app/
CURRENT_DIR = os.path.dirname(__file__)
PARENT_DIR = os.path.dirname(CURRENT_DIR)
if PARENT_DIR not in sys.path:
    sys.path.insert(0, PARENT_DIR)

from app.state import ensure_state, reset_chat, add_message, get_history
from app.ui import sidebar_controls, render_chat
from app.utils import load_env_once, get_api_key, prune_history
from app.gemini_client import stream_chat


st.set_page_config(page_title="Gemini Chat (Streamlit)", page_icon="💬", layout="wide")
load_env_once()
ensure_state()

# Sidebar controls
sidebar_controls()

st.title("💬 Gemini Chat")

# Chat history render
messages = get_history()
render_chat(messages)

# Input area
if prompt := st.chat_input("Ask anything..."):
    add_message("user", prompt)
    api_key = get_api_key()
    if not api_key:
        with st.chat_message("assistant"):
            st.error("Missing GEMINI_API_KEY. Add it in the sidebar, .env, or Streamlit Secrets.")
    else:
        with st.chat_message("assistant"):
            # Stream the response incrementally
            history_pruned = prune_history(get_history())
            stream = stream_chat(
                model_name=st.session_state["model"],
                api_key=api_key,
                system_prompt=st.session_state.get("system_prompt", ""),
                history=history_pruned,
                user_message=prompt,
                temperature=st.session_state["temperature"],
                top_p=st.session_state["top_p"],
            )
            placeholder = st.empty()
            output = ""
            for chunk in stream:
                output += chunk
                placeholder.markdown(output)
            add_message("assistant", output)

col1, col2 = st.columns(2)
with col1:
    if st.button("Clear history", use_container_width=True):
        reset_chat()
        st.rerun()
with col2:
    if st.download_button(
        label="Download chat as Markdown",
        data="\n\n".join([f"**{m['role'].capitalize()}:**\n\n{m['content']}" for m in get_history()]),
        file_name="chat.md",
        mime="text/markdown",
        use_container_width=True,
    ):
        pass
