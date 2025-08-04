import streamlit as st
import fitz  # PyMuPDF
from openai import OpenAI
from deep_translator import GoogleTranslator

# 🔑 Initialize OpenAI (replace with your key)
import os
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("📄 MyGov Translator AI")

uploaded_pdf = st.file_uploader("Upload a Government Scheme PDF", type=["pdf"])

if uploaded_pdf:
    # 📌 Extract text from PDF
    pdf_document = fitz.open(stream=uploaded_pdf.read(), filetype="pdf")
    text = ""
    for page in pdf_document:
        text += page.get_text()

    st.subheader("Extracted Text (Preview)")
    st.write(text[:1000] + "...")

    # 📌 Summarize with GPT
    if st.button("Summarize & Translate"):
        with st.spinner("Summarizing in English..."):
            prompt = f"Summarize this government scheme in 5 bullet points:\n{text[:4000]}"
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )
            summary = response.choices[0].message.content

        st.subheader("Summary in Simple English")
        st.write(summary)

        # 📌 Translate to Hindi
        with st.spinner("Translating to Hindi..."):
            translation_hi = GoogleTranslator(source='auto', target='hi').translate(summary)
        st.subheader("Summary in Hindi")
        st.write(translation_hi)

        # 📌 Translate to Telugu
        with st.spinner("Translating to Telugu..."):
            translation_te = GoogleTranslator(source='auto', target='te').translate(summary)
        st.subheader("Summary in Telugu")
        st.write(translation_te)
