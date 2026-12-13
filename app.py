"""Streamlit interface for the resume analyser."""
import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

from analyzer import analyze, extract_text, to_markdown

load_dotenv()
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")
st.title("AI Resume Analyzer")
st.caption("Your resume text is sent to OpenAI for analysis. This app does not save it.")

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("OPENAI_API_KEY is not set. Copy .env.example to .env and add your key.")
    st.stop()

model = st.sidebar.selectbox("Model", ["gpt-6-luna", "gpt-6.2-sol", "gpt-6.3-astra"])
upload = st.file_uploader("Resume", type=["pdf", "docx", "txt"])
job = st.text_area("Job description (optional)", height=180)

if st.button("Analyze", type="primary", disabled=upload is None):
    try:
        with st.spinner("Analyzing..."):
            text = extract_text(upload.name, upload.getvalue())
            result = analyze(OpenAI(api_key=api_key), model, text, job)
    except Exception as error:  # show any parsing or API failure to the user
        st.error(f"Could not analyze the resume: {error}")
        st.stop()

    st.metric("Score", f"{result.score}/100")
    st.write(result.summary)
    for title, items in (
        ("Strengths", result.strengths),
        ("Gaps", result.gaps),
        ("Missing keywords", result.missing_keywords),
    ):
        if items:
            st.subheader(title)
            for item in items:
                st.markdown(f"- {item}")
    if result.rewrites:
        st.subheader("Suggested rewrites")
        for rewrite in result.rewrites:
            st.markdown(f"**Before:** {rewrite.original}\n\n**After:** {rewrite.improved}")
    st.download_button("Download report", to_markdown(result), "resume_report.md")
