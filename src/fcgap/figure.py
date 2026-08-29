# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from fcgap.claims import require_clean
from fcgap.config import MAX_FIGURES
from fcgap.errors import FigureCapError


def _cap(n: int) -> None:
    if n > MAX_FIGURES:
        raise FigureCapError(f"this tree stops at {MAX_FIGURES} figures")


def write_hydrograph(dest: Path, *, fit: dict[str, Any], title: str, subtitle: str) -> Path:
    require_clean(title, source="fig1_title")
    require_clean(subtitle, source="fig1_sub")
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.dates as mdates
    import matplotlib.pyplot as plt

    ho = fit["holdout"]
    dates = [datetime.strptime(str(x)[:10], "%Y-%m-%d") for x in ho["dates"]]
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.plot(dates, ho["indy_cfs"], color="#222222", lw=1.4, label="Indianapolis 00060")
    ax.plot(
        dates,
        ho["persistence_cfs"],
        color="#7a7a7a",
        lw=1.0,
        ls="--",
        label="Indianapolis 00060 lag 1 d",
    )
    ax.plot(
        dates,
        ho["nora_only_cfs"],
        color="#b36b00",
        lw=1.1,
        label="Nora 00060 lag 1 d scaled",
    )
    ax.plot(
        dates,
        ho["nora_plus_fc_cfs"],
        color="#1b6ca8",
        lw=1.2,
        label="Nora + Fall Creek lag 1 d",
    )
    ax.set_ylabel("USGS daily mean 00060 (cfs)")
    ax.set_title(title, fontsize=10)
    ax.legend(loc="upper left", fontsize=7, frameon=False)
    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    fig.text(0.5, 0.02, subtitle, ha="center", fontsize=8)
    fig.subplots_adjust(bottom=0.16, top=0.88, left=0.12, right=0.98)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest, dpi=130)
    plt.close(fig)
    return dest


def write_contributions(dest: Path, *, fit: dict[str, Any], title: str, subtitle: str) -> Path:
    require_clean(title, source="fig2_title")
    require_clean(subtitle, source="fig2_sub")
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ho = fit["holdout"]
    nora_c = ho["nora_contrib_cfs"]
    fc_c = ho["fc_contrib_cfs"]
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.scatter(nora_c, fc_c, s=8, c="#1b6ca8", alpha=0.45, linewidths=0)
    ax.axhline(0.0, color="#888888", lw=0.6)
    ax.axvline(0.0, color="#888888", lw=0.6)
    ax.set_xlabel("Nora lag-1 contribution (cfs)")
    ax.set_ylabel("Fall Creek lag-1 contribution (cfs)")
    ax.set_title(title, fontsize=10)
    fig.text(0.5, 0.02, subtitle, ha="center", fontsize=8)
    fig.subplots_adjust(bottom=0.16, top=0.88, left=0.16, right=0.98)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest, dpi=130)
    plt.close(fig)
    return dest


def write_two(log_dir: Path, *, fit: dict[str, Any]) -> list[Path]:
    indy = fit["skill"]["indianapolis"]["nora_plus_fall_creek"]
    cn = float(indy["coef_nora"])
    cf = float(indy["coef_fall_creek"])
    paths = [
        write_hydrograph(
            log_dir / "hydrograph.png",
            fit=fit,
            title="Indianapolis holdout: USGS daily mean 00060",
            subtitle="Observed Indy 00060, Indy lag 1 d, Nora lag 1 d, Nora plus Fall Creek lag 1 d. cfs.",
        ),
        write_contributions(
            log_dir / "contributions.png",
            fit=fit,
            title="Holdout contributions at Indianapolis",
            subtitle=(
                f"OLS {cn:.2f} on Nora, {cf:.2f} on Fall Creek Millersville. "
                "Not a routing mass balance."
            ),
        ),
    ]
    _cap(len(paths))
    return paths
