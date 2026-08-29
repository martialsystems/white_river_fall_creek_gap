# Methodology: Fall Creek plus Nora versus Nora-only at Indianapolis / Centerton

Question: Does lagged Fall Creek (Q) (plus Nora) beat Nora-only persistence at Indianapolis / Centerton on the same WY2019 to 2020 split?

Live science is `962d503`. Yes at Indianapolis: 1,265 vs 1,450 vs 1,550 vs cited NWM 1,994. Nora-only loses to Indianapolis persistence: the increment is Fall Creek, not more White River. Centerton 1,734 vs 1,795 is a weak yes. Eagle Creek and the rest of that reach are still open.

Features are lag-1 USGS daily mean 00060 at Nora (03351000) and lag-1 00060 at FALL CREEK AT MILLERSVILLE, IN (03352500). Labels are WHITE RIVER AT INDIANAPOLIS, IN (03353000) and WHITE RIVER NEAR CENTERTON, IN (03354000). Persistence is lag-1 00060 at the target gage.

03352875 FALL CREEK AT 16TH STREET AT INDIANAPOLIS, IN starts 2017-09-30 and cannot fill the locked train. 03349000 WHITE RIVER AT NOBLESVILLE, IN is the documented alternate if Millersville 00060 is empty. Millersville is complete on 2016-10-01 to 2020-12-31, so Noblesville is unused.

Anderson→Nora 971 vs 1,243 vs 1,316 and NWM Indianapolis 1,994 / Centerton 2,414 are cited from `58859be` and `fa2e315`. This repo does not download NWM.

OLS weight 2.89 on Millersville is not a mass-conserving routing of Fall Creek into White River. Daily 00060. No 2026. None of that flips 1,265 < 1,550.

## Layers

| Layer | Role | Source |
|-------|------|--------|
| Feature | lag-1 00060 | NWIS 03351000 Nora |
| Feature | lag-1 00060 | NWIS 03352500 FALL CREEK AT MILLERSVILLE, IN |
| Label | 00060 | NWIS 03353000 Indianapolis |
| Label | 00060 | NWIS 03354000 Centerton |
| Split | same as NWM-error / Anderson-Nora | Train through 2018-09-30, hold out 2018-10-01 to 2020-12-31 |

Lag locked at 1 calendar day. Train-only OLS. No tau* search. No 2026 overlay.

## Figures

1. Holdout hydrograph at Indianapolis: observed 00060, target lag 1 d, Nora-only, Nora plus Fall Creek. cfs.
2. Scatter of Nora vs Fall Creek OLS contributions on that holdout. Caption: weight 2.89 is OLS, not routing mass balance.

## Claims

Allowed: lagged Fall Creek 00060 plus Nora versus Nora-only at Indianapolis; Millersville as the official Fall Creek site with a clean daily record; citing Anderson-Nora and NWM RMSEs; Nora-only losing to Indianapolis persistence as the control that the increment is Fall Creek.

Banned: P as a forecast; HAND as a FIRM; lag-scatter as inundation; inverting Q to feet; a third figure; restamping NWM-error; calling 03353500 Fall Creek; inventing a tributary when 00060 is empty; treating Centerton 1,734 vs 1,795 as a closed reach.
