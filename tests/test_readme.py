# Copyright (c) 2026 Martial Systems LLC

from pathlib import Path

from fcgap.claims import scan_text
from fcgap.config import FALL_CREEK_ID, FALL_CREEK_NAME, QUESTION

REPO = Path(__file__).resolve().parents[1]


def test_readme_opens_with_the_question() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    body = "\n".join(text.splitlines()[1:]).lstrip()
    assert body.startswith(QUESTION)
    assert FALL_CREEK_ID in text
    assert FALL_CREEK_NAME in text
    assert "03353000" in text
    assert "03354000" in text
    assert "03351000" in text
    assert "fa2e315" in text
    assert "58859be" in text
    assert "00060" in text
    assert "p_sfha" in text
    assert "962d503" in text
    assert "1,265" in text
    assert "1,550" in text
    assert "1,450" in text
    assert "more White River" in text
    assert "weak yes" in text
    assert "explains Centerton" not in text
    assert "16TH STREET" in text
    assert "yesterday" not in text.lower()
    assert "03353500" not in text
    assert scan_text(text) == []
    assert "—" not in text
    assert "What it is not" not in text
