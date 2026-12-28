import streamlit as st
from pypdf import PdfReader
st.title("Enterprise Ai Copilot")
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
if uploaded_file is not None:
    pdf = PdfReader(uploaded_file)
    text = ""
    for page in pdf.pages:
        text += page.extract_text()
    st.write(text)
st.subheader("Welcome to the Enterprise AI Copilot")
question = st.text_input("Ask your question:")
from openai import OpenAI
client = OpenAI()
if question:
    response = client.responses.create(model="gpt-4.1-mini", input=question)
    st.write(response.output_text)