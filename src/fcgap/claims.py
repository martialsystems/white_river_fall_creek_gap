# Copyright (c) 2026 Martial Systems LLC
"""Fail closed: gage lag, not inundation, not feet."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from fcgap.errors import ClaimBanError

_BANS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("casualty", re.compile(r"\b(deaths?|fatalit(?:y|ies)|casualt(?:y|ies)|killed)\b", re.I)),
    ("climate", re.compile(r"\b(cmip\d*|downscal(?:e|ed|ing)|gcm)\b", re.I)),
    ("p100", re.compile(r"\b100-year\s+exceedance\b", re.I)),
    ("forecast", re.compile(r"\bP\(sfha\s*\|\s*hydro\)\s+is\s+(?:a\s+)?(?:flood\s+)?forecast\b", re.I)),
    ("hand_firm", re.compile(r"\bHAND (?:mask|wet(?: area)?|bathtub) is (?:a |the )?FIRM\b", re.I)),
    ("lag_wet", re.compile(r"\blag[- ](?:scatter|correlation|map) is (?:a |the )?(?:wet mask|inundation)\b", re.I)),
    ("flood_warning", re.compile(r"\bflood warning\b|\bemergency forecast\b", re.I)),
    ("feet_invert", re.compile(r"\binvert(?:ed|ing)? (?:Nora |Indy |Indianapolis )?Q to feet\b", re.I)),
    ("nwm_repull", re.compile(r"\bre-pull(?:ed|ing)? NWM\b", re.I)),
    ("flood_ai", re.compile(r"\bflood AI\b", re.I)),
    ("invented_trib", re.compile(r"\b03353500 is Fall Creek\b", re.I)),
    ("centerton_closed", re.compile(r"\bFall Creek explains Centerton\b", re.I)),
)


def scan_text(text: str) -> list[str]:
    return [name for name, pat in _BANS if pat.search(text or "")]


def require_clean(text: str, *, source: str) -> None:
    hits = scan_text(text)
    if hits:
        raise ClaimBanError(f"{source}: banned claims {hits}")
    if "—" in (text or ""):
        raise ClaimBanError(f"{source}: em dash")


def require_paths_clean(paths: Iterable[Path]) -> None:
    for path in paths:
        if path.is_file():
            require_clean(path.read_text(encoding="utf-8"), source=str(path))
