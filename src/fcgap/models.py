# Copyright (c) 2026 Martial Systems LLC
"""Lag-1 Nora and lag-1 Fall Creek. Targets are Indianapolis and Centerton. Lag frozen at 1."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.linear_model import LinearRegression

from fcgap.config import (
    CENTERTON_ID,
    FALL_CREEK_ID,
    INDY_ID,
    LAG_DAYS,
    NORA_ID,
    NWM_CENTERTON_RMSE_CFS,
    NWM_CITATION,
    NWM_INDY_RMSE_CFS,
    SIXTEENTH_ID,
)
from fcgap.errors import LeakError, SplitError
from fcgap.pack import QPack
from fcgap.split import assert_temporal, temporal_masks


def rmse(y: np.ndarray, yhat: np.ndarray) -> float:
    e = np.asarray(y, dtype=float) - np.asarray(yhat, dtype=float)
    ok = np.isfinite(e)
    return float(np.sqrt(np.mean(e[ok] * e[ok]))) if ok.any() else float("nan")


def mae(y: np.ndarray, yhat: np.ndarray) -> float:
    e = np.abs(np.asarray(y, dtype=float) - np.asarray(yhat, dtype=float))
    ok = np.isfinite(e)
    return float(np.mean(e[ok])) if ok.any() else float("nan")


def _lag(arr: np.ndarray, k: int) -> np.ndarray:
    if k < 0:
        raise SplitError("negative lag is a future leak")
    src = np.asarray(arr, dtype=float)
    if k == 0:
        return src.copy()
    out = np.full(arr.shape, np.nan, dtype=float)
    out[k:] = src[:-k]
    return out


def _verdict(fc_rmse: float, nora_rmse: float, pers_rmse: float) -> str:
    if fc_rmse < nora_rmse and fc_rmse < pers_rmse:
        return "fall_creek_beats_nora_and_persistence"
    if fc_rmse < nora_rmse:
        return "fall_creek_beats_nora_not_persistence"
    return "nora_only_enough"


def _fit_one(
    *,
    nora_l1: np.ndarray,
    fc_l1: np.ndarray,
    y: np.ndarray,
    train_all: np.ndarray,
    hold_all: np.ndarray,
    nwm_cited: float,
) -> dict[str, Any]:
    pers = _lag(y, LAG_DAYS)
    ok = np.isfinite(nora_l1) & np.isfinite(fc_l1) & np.isfinite(y) & np.isfinite(pers)
    train, hold = train_all & ok, hold_all & ok
    if not train.any() or not hold.any():
        raise SplitError("no valid rows after lag")
    x_n = nora_l1.reshape(-1, 1)
    x_both = np.column_stack([nora_l1, fc_l1])
    lr_n = LinearRegression()
    lr_n.fit(x_n[train], y[train])
    lr_b = LinearRegression()
    lr_b.fit(x_both[train], y[train])
    yhat_n = lr_n.predict(x_n[hold])
    yhat_b = lr_b.predict(x_both[hold])
    y_ho, pers_ho = y[hold], pers[hold]
    skill = {
        "persistence_target": {"rmse_cfs": rmse(y_ho, pers_ho), "mae_cfs": mae(y_ho, pers_ho)},
        "nora_only": {
            "rmse_cfs": rmse(y_ho, yhat_n),
            "mae_cfs": mae(y_ho, yhat_n),
            "scale": float(lr_n.coef_[0]),
            "intercept": float(lr_n.intercept_),
            "lag_days": LAG_DAYS,
        },
        "nora_plus_fall_creek": {
            "rmse_cfs": rmse(y_ho, yhat_b),
            "mae_cfs": mae(y_ho, yhat_b),
            "coef_nora": float(lr_b.coef_[0]),
            "coef_fall_creek": float(lr_b.coef_[1]),
            "intercept": float(lr_b.intercept_),
            "lag_days": LAG_DAYS,
        },
        "nwm_cited": {"rmse_cfs": nwm_cited, "source": NWM_CITATION},
    }
    return {
        "skill": skill,
        "verdict": _verdict(
            skill["nora_plus_fall_creek"]["rmse_cfs"],
            skill["nora_only"]["rmse_cfs"],
            skill["persistence_target"]["rmse_cfs"],
        ),
        "hold": hold,
        "pers_ho": pers_ho,
        "nora_only_ho": yhat_n,
        "nora_plus_fc_ho": yhat_b,
        "nora_contrib_ho": float(lr_b.coef_[0]) * nora_l1[hold],
        "fc_contrib_ho": float(lr_b.coef_[1]) * fc_l1[hold],
    }


def fit_pack(pack: QPack) -> dict[str, Any]:
    nora = np.asarray(pack.nora_cfs, dtype=float)
    fc = np.asarray(pack.fall_creek_cfs, dtype=float)
    indy = np.asarray(pack.indy_cfs, dtype=float)
    cent = np.asarray(pack.centerton_cfs, dtype=float)
    train_all, hold_all = temporal_masks(pack.dates)
    assert_temporal(pack.dates, train_all, hold_all)
    nora_l1 = _lag(nora, LAG_DAYS)
    fc_l1 = _lag(fc, LAG_DAYS)
    if LAG_DAYS != 1:
        raise SplitError("lag is locked at 1 calendar day")
    indy_fit = _fit_one(
        nora_l1=nora_l1,
        fc_l1=fc_l1,
        y=indy,
        train_all=train_all,
        hold_all=hold_all,
        nwm_cited=NWM_INDY_RMSE_CFS,
    )
    cent_fit = _fit_one(
        nora_l1=nora_l1,
        fc_l1=fc_l1,
        y=cent,
        train_all=train_all,
        hold_all=hold_all,
        nwm_cited=NWM_CENTERTON_RMSE_CFS,
    )
    ho = indy_fit["hold"]
    return {
        "lag_days": LAG_DAYS,
        "lag1_locked": True,
        "skill": {"indianapolis": indy_fit["skill"], "centerton": cent_fit["skill"]},
        "verdict": {
            "indianapolis": indy_fit["verdict"],
            "centerton": cent_fit["verdict"],
        },
        "predictor_sites": [NORA_ID, FALL_CREEK_ID],
        "label_sites": [INDY_ID, CENTERTON_ID],
        "holdout": {
            "dates": pack.dates[ho],
            "indy_cfs": indy[ho],
            "persistence_cfs": indy_fit["pers_ho"],
            "nora_only_cfs": indy_fit["nora_only_ho"],
            "nora_plus_fc_cfs": indy_fit["nora_plus_fc_ho"],
            "nora_contrib_cfs": indy_fit["nora_contrib_ho"],
            "fc_contrib_cfs": indy_fit["fc_contrib_ho"],
            "indy_intercept": indy_fit["skill"]["nora_plus_fall_creek"]["intercept"],
        },
    }


def assert_features_clean(fit: dict[str, Any]) -> None:
    preds = list(fit.get("predictor_sites") or [])
    banned = {INDY_ID, CENTERTON_ID, SIXTEENTH_ID}
    hit = banned.intersection(preds)
    if hit:
        raise LeakError(f"banned site in X: {sorted(hit)}")
    if FALL_CREEK_ID not in preds or NORA_ID not in preds:
        raise LeakError("Nora and Fall Creek Millersville must be the features")
    if fit.get("lag_days") != 1 or not fit.get("lag1_locked"):
        raise SplitError("lag is locked at 1 calendar day")
