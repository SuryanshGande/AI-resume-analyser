# AI Resume Analyzer

A Streamlit app that reviews a resume with the OpenAI API, on its own or against a job description.

## Features

- PDF, DOCX and TXT upload
- Score, strengths, gaps, missing keywords and suggested rewrites
- Structured model output validated with Pydantic
- Downloadable report

## Setup

Requires Python 3.10 or later and an OpenAI API key. API usage is billed by OpenAI.

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env             # Windows: copy .env.example .env
    # add your key to .env
    streamlit run app.py

Run the tests with `pip install pytest` and then `pytest`.

## Limitations

The score is a model's opinion, not an applicant tracking system result, and can vary between runs. Scanned image resumes are not supported.

Built with help from Claude, an AI model.
