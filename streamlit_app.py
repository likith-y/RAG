import streamlit as st
import requests

st.set_page_config(page_title="PDF RAG Chatbot")

st.title("📄 PDF RAG Chatbot")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    files = {
        "file": uploaded_file.getvalue()
    }

    response = requests.post(
        "http://127.0.0.1:8000/upload",
        files={"file": uploaded_file}
    )

    st.success(response.json())

question = st.text_input("Ask a question")

if st.button("Ask"):
    response = requests.post(
        "http://127.0.0.1:8000/query",
        json={"question": question}
    )

    st.write("### Answer")
    st.write(response.json())