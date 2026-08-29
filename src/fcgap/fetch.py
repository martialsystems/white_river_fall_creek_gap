# Copyright (c) 2026 Martial Systems LLC
"""NWIS only. No NWM. No 2026 overlay. Empty Fall Creek 00060 stops."""

from __future__ import annotations

from datetime import date
from typing import Any

import numpy as np

from fcgap.config import (
    CENTERTON_ID,
    FALL_CREEK_ID,
    FALL_CREEK_NAME,
    INDY_ID,
    LIVE_END,
    LIVE_START,
    NORA_ID,
)
from fcgap.errors import FetchError
from fcgap.nwis import fetch_four
from fcgap.pack import QPack


def fetch_live(*, start: date = LIVE_START, end: date = LIVE_END, get_json_fn=None) -> tuple[QPack, dict[str, Any]]:
    series = fetch_four(start=start, end=end, get_json_fn=get_json_fn)
    dates = np.arange(np.datetime64(start.isoformat()), np.datetime64(end.isoformat()) + np.timedelta64(1, "D"))

    def align(site: str) -> np.ndarray:
        m = series[site]
        return np.array([m.get(d, np.nan) for d in dates], dtype=float)

    fc = align(FALL_CREEK_ID)
    nora = align(NORA_ID)
    indy = align(INDY_ID)
    cent = align(CENTERTON_ID)
    if not np.isfinite(fc).any():
        raise FetchError(f"Fall Creek 00060 is empty at {FALL_CREEK_ID} {FALL_CREEK_NAME}")
    if not np.isfinite(nora).any():
        raise FetchError("Nora 00060 has no overlap")
    if not np.isfinite(indy).any():
        raise FetchError("Indianapolis 00060 has no overlap")
    if not np.isfinite(cent).any():
        raise FetchError("Centerton 00060 has no overlap")
    pack = QPack(
        dates=dates,
        nora_cfs=nora,
        fall_creek_cfs=fc,
        indy_cfs=indy,
        centerton_cfs=cent,
        source="nwis_dv_00060",
        extra={
            "fall_creek_id": FALL_CREEK_ID,
            "fall_creek_name": FALL_CREEK_NAME,
            "sites": [FALL_CREEK_ID, NORA_ID, INDY_ID, CENTERTON_ID],
        },
    )
    return pack, {"sites": pack.extra["sites"], "n_days": pack.n_days, "fall_creek_name": FALL_CREEK_NAME}
