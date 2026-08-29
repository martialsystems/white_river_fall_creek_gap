# Copyright (c) 2026 Martial Systems LLC

from fcgap.claims import scan_text
from fcgap.config import QUESTION


def test_question_and_bans() -> None:
    assert scan_text(QUESTION) == []
    assert "lag_wet" in scan_text("lag-scatter is a wet mask")
    assert "nwm_repull" in scan_text("re-pulling NWM")
    assert "invented_trib" in scan_text("03353500 is Fall Creek")
    assert "feet_invert" in scan_text("inverting Nora Q to feet")
    assert "centerton_closed" in scan_text("Fall Creek explains Centerton")
