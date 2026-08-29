# Copyright (c) 2026 Martial Systems LLC

import json
from pathlib import Path

from fcgap.config import (
    CENTERTON_ID,
    FALL_CREEK_ID,
    INDY_ID,
    NORA_ID,
    NWM_INDY_PERS_RMSE_CFS,
    SIXTEENTH_ID,
)
from fcgap.errors import LeakError
from fcgap.fixture import build_fixture
from fcgap.models import assert_features_clean, fit_pack

LIVE_REPORT = Path(__file__).resolve().parents[1] / "logs" / "nora_live" / "stage_c_report.json"


def test_fixture_fall_creek_beats_nora_only() -> None:
    fit = fit_pack(build_fixture())
    assert fit["lag_days"] == 1
    assert fit["lag1_locked"] is True
    assert fit["predictor_sites"] == [NORA_ID, FALL_CREEK_ID]
    assert INDY_ID not in fit["predictor_sites"]
    assert CENTERTON_ID not in fit["predictor_sites"]
    assert SIXTEENTH_ID not in fit["predictor_sites"]
    assert_features_clean(fit)
    indy = fit["skill"]["indianapolis"]
    assert indy["nora_plus_fall_creek"]["rmse_cfs"] < indy["nora_only"]["rmse_cfs"]
    assert indy["nora_plus_fall_creek"]["coef_fall_creek"] > 0.3
    assert fit["skill"]["indianapolis"]["nwm_cited"]["source"] == "fa2e315"
    dirty = dict(fit)
    dirty["predictor_sites"] = [NORA_ID, FALL_CREEK_ID, INDY_ID]
    try:
        assert_features_clean(dirty)
        raise AssertionError("expected leak")
    except LeakError:
        pass


def test_live_indy_persistence_matches_nwm_citation() -> None:
    if not LIVE_REPORT.is_file():
        return
    report = json.loads(LIVE_REPORT.read_text(encoding="utf-8"))
    pers = report["skill"]["indianapolis"]["persistence_target"]["rmse_cfs"]
    assert abs(pers - NWM_INDY_PERS_RMSE_CFS) < 0.05
    assert report["skill"]["indianapolis"]["nora_plus_fall_creek"]["rmse_cfs"] < pers
    assert report["nwm_citation"] == "fa2e315"
    assert report["anderson_nora_citation"] == "58859be"
