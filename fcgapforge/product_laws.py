# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from typing import Any


def laws() -> list[dict[str, Any]]:
    from fcgapforge.graphs.claim_bans import build_graph as claim_bans
    from fcgapforge.graphs.fetch_nwis import build_graph as fetch_nwis
    from fcgapforge.graphs.no_p_sfha import build_graph as no_p_sfha
    from fcgapforge.graphs.temporal_split import build_graph as temporal_split

    return [
        {
            "id": "fcgap.no_p_sfha",
            "build": no_p_sfha,
            "state": {"p_sfha_feature": False, "p_sfha_label": False, "p_sfha_figure": False},
            "allow_decisions": ["allow"],
        },
        {
            "id": "fcgap.temporal_split",
            "build": temporal_split,
            "state": {"temporal_ok": True, "lag1_locked": True, "invented_tributary": False},
            "allow_decisions": ["allow"],
        },
        {
            "id": "fcgap.fetch_nwis",
            "build": fetch_nwis,
            "state": {"nwis_ok": True, "fall_creek_ok": True, "nwm_repull": False, "invented_tributary": False},
            "allow_decisions": ["allow"],
        },
        {
            "id": "fcgap.claim_bans",
            "build": claim_bans,
            "state": {"lag_as_wet_mask": False, "flood_warning": False, "feet_invert": False, "n_figures": 2},
            "allow_decisions": ["allow"],
        },
    ]
