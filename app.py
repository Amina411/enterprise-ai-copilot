import streamlit as st
from pypdf import PdfReader
import base64
from pathlib import Path

image = Path(__file__).with_name("background.jpg")
encoded = base64.b64encode(image.read_bytes()).decode()

st.markdown(f"""
<style>
.stApp {{
    background-image: linear-gradient(
        rgba(5, 15, 35, 0.85),
        rgba(5, 15, 35, 0.85)
    ), url("data:image/jpeg;base64,{encoded}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}
.stApp h1, .stApp h2, .stApp h3,
.stApp p, .stApp label {{
    color: #E6F1FF;
}}
</style>
""", unsafe_allow_html=True)
st.title("Enterprise Ai Copilot")

st.subheader("Welcome to the Enterprise AI Copilot")
question = st.text_input("Ask your question:")
from openai import OpenAI
client = OpenAI()
if question:
    response = client.responses.create(model="gpt-4.1-mini", input=question)
    st.write(response.output_text)

st.subheader("pdf document analysis")
uploaded_file = st.file_uploader("Upload a PDF file for analysis", type=["pdf"])
if uploaded_file is not None:
    pdf = PdfReader(uploaded_file)
    text = ""
    for page in pdf.pages:
        text += page.extract_text()
    st.expander("view document content").write(text)
    analysis = st.selectbox(
        "Select Analysis Type",
        [
            "Custom Question",
            "Document Summary",
            "Governance and Compliance Risks",
            "Risk Mitigation Strategies",
            "Actionable Recommendations"
        ]
    )
    if analysis == "Custom Question":
        question = st.text_input("Ask your question about the PDF")
    else:
                 question = f"Perform {analysis} using only the uploaded document. If there is insufficient evidence, say so."    
    if question:
        response = client.responses.create(model="gpt-4.1-mini", input=f"Analyze the following PDF content and answer the question: {question}\n\nPDF Content:\n{text}")
        st.write(response.output_text)
