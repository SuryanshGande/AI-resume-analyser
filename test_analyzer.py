import io
from types import SimpleNamespace

import pytest
from docx import Document

from analyzer import Analysis, analyze, extract_text, to_markdown


def sample(score=70):
    return Analysis(score=score, summary="ok", strengths=["Python"], gaps=[],
                    missing_keywords=[], rewrites=[])


def test_extract_txt_and_docx():
    assert extract_text("a.TXT", b" hello ") == "hello"
    buffer = io.BytesIO()
    document = Document()
    document.add_paragraph("Skills: Python")
    document.save(buffer)
    assert extract_text("a.docx", buffer.getvalue()) == "Skills: Python"


@pytest.mark.parametrize("name,data", [("a.png", b"x"), ("a.txt", b"  ")])
def test_extract_rejects_bad_input(name, data):
    with pytest.raises(ValueError):
        extract_text(name, data)


def test_analyze_clamps_score():
    reply = SimpleNamespace(output_parsed=sample(140))
    client = SimpleNamespace(responses=SimpleNamespace(parse=lambda **_: reply))
    assert analyze(client, "m", "resume").score == 100


def test_report_skips_empty_sections():
    report = to_markdown(sample())
    assert "## Strengths" in report and "## Gaps" not in report
