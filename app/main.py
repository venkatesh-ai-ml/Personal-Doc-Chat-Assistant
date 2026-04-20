import streamlit as st
import sys
import os

# Add the project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.pipeline import answer_question
from app.components import render_chat, render_sidebar
from app.utils import initialize_session_state

st.set_page_config(page_title="Personal Document Chat Assistant", layout="wide")

initialize_session_state()

st.title("📂 Personal Document Chat Assistant")

# Sidebar
render_sidebar()

# Chat Interface
user_input = st.chat_input("Ask something about your documents...")

if user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    with st.spinner("Thinking..."):
        response = answer_question(user_input)

    st.session_state.chat_history.append({"role": "assistant", "content": response})

render_chat()