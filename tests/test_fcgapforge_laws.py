# Copyright (c) 2026 Martial Systems LLC

import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from fcgapforge._bootstrap import ensure_paths

ensure_paths()

from graphforge.product_law import LawBlockedError

from fcgapforge.gate import require_claims, require_fetch, require_no_p_sfha, require_split
from fcgapforge.product_laws import laws


def test_laws() -> None:
    require_no_p_sfha(thread_id="t.p")
    with pytest.raises(LawBlockedError):
        require_no_p_sfha(p_sfha_feature=True, thread_id="t.p.bad")
    require_split(thread_id="t.s")
    with pytest.raises(LawBlockedError):
        require_split(lag1_locked=False, thread_id="t.s.lag")
    with pytest.raises(LawBlockedError):
        require_split(invented_tributary=True, thread_id="t.s.trib")
    require_fetch(nwis_ok=True, fall_creek_ok=True, thread_id="t.f")
    with pytest.raises(LawBlockedError):
        require_fetch(nwis_ok=True, fall_creek_ok=True, nwm_repull=True, thread_id="t.f.nwm")
    with pytest.raises(LawBlockedError):
        require_fetch(nwis_ok=True, fall_creek_ok=False, thread_id="t.f.fc")
    require_claims(n_figures=2, thread_id="t.c")
    with pytest.raises(LawBlockedError):
        require_claims(n_figures=3, thread_id="t.c.fig")
    assert {row["id"] for row in laws()} == {
        "fcgap.no_p_sfha",
        "fcgap.temporal_split",
        "fcgap.fetch_nwis",
        "fcgap.claim_bans",
    }
