# Copyright (c) 2026 Martial Systems LLC

from datetime import date

import numpy as np
import pytest

from http.client import IncompleteRead
from unittest.mock import patch

from fcgap.config import FALL_CREEK_ID
from fcgap.errors import FetchError
from fcgap.fetch import fetch_live
from fcgap.http import get_bytes
from fcgap.nwis import parse_dv_q


def test_parse_dv() -> None:
    doc = {
        "value": {
            "timeSeries": [
                {
                    "variable": {"variableCode": [{"value": "00060"}]},
                    "values": [{"value": [{"dateTime": "2019-07-01T00:00:00.000", "value": "400"}]}],
                }
            ]
        }
    }
    assert parse_dv_q(doc)[np.datetime64("2019-07-01")] == 400.0


def test_empty_fall_creek_stops(monkeypatch: pytest.MonkeyPatch) -> None:
    def boom(**kwargs):
        del kwargs
        raise FetchError(f"NWIS daily 00060 is empty for {FALL_CREEK_ID}")

    monkeypatch.setattr("fcgap.fetch.fetch_four", boom)
    with pytest.raises(FetchError, match="empty"):
        fetch_live(start=date(2019, 7, 1), end=date(2019, 7, 2))


def test_incomplete_read_is_retried(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("fcgap.http.time.sleep", lambda *_: None)
    calls = {"n": 0}

    class _Resp:
        def read(self):
            calls["n"] += 1
            if calls["n"] == 1:
                raise IncompleteRead(b"partial")
            return b'{"ok": true}'

        def __enter__(self):
            return self

        def __exit__(self, *args):
            del args
            return False

    with patch("fcgap.http.urlopen", return_value=_Resp()):
        assert get_bytes("https://example.invalid/nwis") == b'{"ok": true}'
    assert calls["n"] == 2
