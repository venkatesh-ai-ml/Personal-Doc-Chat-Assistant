import streamlit as st
import os
from core.pipeline import process_documents

def render_sidebar():
    st.sidebar.header("📁 Upload Documents")

    uploaded_files = st.sidebar.file_uploader(
        "Upload PDF or DOCX files",
        type=["pdf", "docx"],
        accept_multiple_files=True
    )

    if uploaded_files:
        os.makedirs("data/raw", exist_ok=True)

        for file in uploaded_files:
            file_path = os.path.join("data/raw", file.name)
            with open(file_path, "wb") as f:
                f.write(file.getbuffer())

        st.sidebar.success("Files uploaded successfully!")

        if st.sidebar.button("🔄 Process Documents", use_container_width=True):
            with st.spinner("Processing documents..."):
                process_documents()
            st.sidebar.success("Processing complete! You can now chat.")

    st.sidebar.divider()

    if st.sidebar.button("Clear Chat"):
        st.session_state.chat_history = []
        st.sidebar.success("Chat cleared!")


def render_chat():
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])