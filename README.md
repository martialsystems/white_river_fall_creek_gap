# White River Fall Creek vs Nora to Indianapolis gap

Does adding Fall Creek help you guess tomorrow's flow at Indianapolis?

Most days, yes. Yesterday at Indianapolis is farther (MAE 649 cfs vs 568 if you add Fall Creek to Nora). On the big days, yes: Nora + Fall Creek drops RMSE from 1,450 to 1,265. Nora-only is worse than yesterday (1,550 / 719): the extra water is Fall Creek, not more White River. NWM at Indianapolis (1,994, `fa2e315`) is last.

So this is not "more White River." It is "the named tributary helps both the peaks and the ordinary day at Indianapolis."

Centerton is a weak yes (1,734 vs 1,795 RMSE; MAE 791 vs 810). Science lock: `962d503`. Anderson already closed Nora (971 vs 1,243 vs 1,316, `58859be`). This tree does not read `p_sfha`.

Fall Creek site: **03352500** FALL CREEK AT MILLERSVILLE, IN. Complete daily 00060 on 2016-10-01 to 2020-12-31. **03352875** FALL CREEK AT 16TH STREET AT INDIANAPOLIS, IN is closer to the mouth but starts 2017-09-30, so it cannot fill train through 2018-09-30. Empty Millersville 00060 would have switched to **03349000** WHITE RIVER AT NOBLESVILLE, IN. Millersville is clean, so Noblesville is unused.

OLS weight 2.89 on Millersville is not a mass-conserving pour of Fall Creek into White River. Same honesty as Anderson scale 2.30: an OLS coefficient on this split, not a routing time. Daily 00060. No 2026. None of that flips 1,265 < 1,550 and 1,265 < 1,450.

This tree does not read `p_sfha` and does not paint HAND. cfs, not feet. Do not restamp NWM-error or Anderson-Nora.

![Figure 1. Holdout hydrograph at Indianapolis](logs/nora_live/hydrograph.png)

Figure 1. Indianapolis 00060, Indianapolis 00060 lag 1 d, scaled Nora 00060 lag 1 d, Nora plus Fall Creek lag 1 d. cfs. 1,265 beats 1,550 and 1,450.

![Figure 2. Nora vs Fall Creek contributions](logs/nora_live/contributions.png)

Figure 2. Holdout OLS contributions at Indianapolis: 0.37 * Nora lag 1 d versus 2.89 * Fall Creek lag 1 d. Weight is not a routing mass balance.

## What was compared

White River, Indiana, upstream to downstream, plus the named tributary:

| USGS site | Official name | Role |
|-----------|---------------|------|
| 03351000 | WHITE RIVER NEAR NORA, IN | Feature: daily mean **00060**, lag 1 calendar day |
| 03352500 | FALL CREEK AT MILLERSVILLE, IN | Feature: daily mean **00060**, lag 1 calendar day |
| 03353000 | WHITE RIVER AT INDIANAPOLIS, IN | Label. Persistence bar is this gage lag 1 d. |
| 03354000 | WHITE RIVER NEAR CENTERTON, IN | Label. Persistence bar is this gage lag 1 d. |

00060 is USGS daily mean discharge in cfs. Not gage height 00065. Not feet. Lag is locked at 1 d (the previous calendar day), not a tau* search.

Nora-only is a train-only scale of Nora lag 1 d. Nora plus Fall Creek is train-only OLS on both lag-1 series. Coefficients from train through 2018-09-30. Holdout 2018-10-01 to 2020-12-31, the same split as NWM-error and Anderson-Nora.

Cited, not recomputed: Anderson→Nora RMSE 971 cfs (`58859be`). NWM v2.1 Indianapolis 1,994 cfs and Centerton 2,414 cfs (`fa2e315`). NWM persistence bars at those gages: Indianapolis 1,450; Centerton 1,795. This live run's Indianapolis persistence is 1,450, the same 00060 series.

## Live skill (holdout 2018-10-01 to 2020-12-31)

| Predictor of Indianapolis 00060 on day t | RMSE (cfs) | MAE (cfs) |
|------------------------------------------|-----------:|----------:|
| 0.37 * Nora lag 1 d + 2.89 * Fall Creek lag 1 d + 207 | 1,265 | 568 |
| Indianapolis 00060 lag 1 calendar day | 1,450 | 649 |
| 1.10 * Nora 00060 lag 1 d + 243 | 1,550 | 719 |
| NWM v2.1 at Indianapolis (cited fa2e315) | 1,994 | n/a |

| Predictor of Centerton 00060 on day t | RMSE (cfs) | MAE (cfs) |
|---------------------------------------|-----------:|----------:|
| Centerton 00060 lag 1 calendar day | 1,795 | 810 |
| 1.53 * Nora 00060 lag 1 d + 747 | 1,953 | 934 |
| 0.63 * Nora lag 1 d + 3.52 * Fall Creek lag 1 d + 703 | 1,734 | 791 |
| NWM v2.1 at Centerton (cited fa2e315) | 2,414 | n/a |

## Stage 0

Synthetic Nora plus an independent Fall Creek pulse routed into Indianapolis so CI recovers a Fall Creek coefficient without NWIS. Fixture under `logs/stage0_fixture/`.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src:. python3 scripts/run_fixture.py logs/stage0_fixture
.venv/bin/python -m pytest tests -q
PYTHONPATH=src:. python3 scripts/run_live.py logs/nora_live
```

Two figures max. Empty Fall Creek 00060 stops (`run_live.py` exit 2).

| File | Role |
|------|------|
| [METHODOLOGY.md](METHODOLOGY.md) | Locked contract |
| [AGENTS.md](AGENTS.md) | Agent rules |
| [CHECKLIST.md](CHECKLIST.md) | Operator list |
| `src/fcgap/` | NWIS 00060, lag-1 OLS, skill, figures |
| `fcgapforge/` | GraphForge pin |

Parents: 
- [![white_river_nwm_error](https://img.shields.io/badge/white__river__nwm__error-2e7d32?style=for-the-badge)](https://github.com/martialsystems/white_river_nwm_error) (Indianapolis persistence 1,450 / NWM 1,994 cited)
- [![white_river_anderson_nora](https://img.shields.io/badge/white__river__anderson__nora-2e7d32?style=for-the-badge)](https://github.com/martialsystems/white_river_anderson_nora) (971 / 1,243 / 1,316 cited)

Write-up: 
- [![White River Q](https://img.shields.io/badge/White_River_Q-2e7d32?style=for-the-badge)](https://gist.github.com/martialsystems/1104e5e47b8a04006ec694d289d43639)

This tree does not read `p_sfha` and is not a flood map.

[![Open the research console](https://img.shields.io/badge/Open_the_research_console-2e7d32?style=for-the-badge)](https://martialsystems.github.io/indiana_wx_pages/)
