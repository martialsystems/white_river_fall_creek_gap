# Copyright (c) 2026 Martial Systems LLC
"""Fall Creek vs the Nora to Indianapolis gap. Does not read p_sfha. Does not download NWM."""

from __future__ import annotations

from datetime import date

QUESTION = (
    "Does lagged Fall Creek (Q) (plus Nora) beat Nora-only persistence at "
    "Indianapolis / Centerton on the same WY2019 to 2020 split?"
)

# Official NWIS names. 03352500 is Millersville, not 16th Street.
# 03352875 FALL CREEK AT 16TH STREET AT INDIANAPOLIS, IN starts 2017-09-30
# and cannot fill train through 2018-09-30. Empty 00060 here would have
# switched to 03349000 WHITE RIVER AT NOBLESVILLE, IN. Millersville is clean.
FALL_CREEK_ID = "03352500"
FALL_CREEK_NAME = "FALL CREEK AT MILLERSVILLE, IN"
NORA_ID = "03351000"
NORA_NAME = "WHITE RIVER NEAR NORA, IN"
INDY_ID = "03353000"
INDY_NAME = "WHITE RIVER AT INDIANAPOLIS, IN"
CENTERTON_ID = "03354000"
CENTERTON_NAME = "WHITE RIVER NEAR CENTERTON, IN"
# Documented unused sites. Not features.
SIXTEENTH_ID = "03352875"
NOBLESVILLE_ID = "03349000"

LAG_DAYS = 1
MAX_FIGURES = 2
# Same window as NWM-error fa2e315 and Anderson-Nora 58859be.
LIVE_START = date(2016, 10, 1)
LIVE_END = date(2020, 12, 31)
TRAIN_END = date(2018, 9, 30)
HOLDOUT_START = date(2018, 10, 1)

# Cited, not recomputed.
ANDERSON_NORA_CITATION = "58859be"
ANDERSON_NORA_RMSE_CFS = 970.78
ANDERSON_NORA_PERS_RMSE_CFS = 1242.80
NWM_CITATION = "fa2e315"
NWM_NORA_RMSE_CFS = 1316.13
NWM_INDY_RMSE_CFS = 1993.77
NWM_CENTERTON_RMSE_CFS = 2414.32
NWM_INDY_PERS_RMSE_CFS = 1450.17
NWM_CENTERTON_PERS_RMSE_CFS = 1794.57

LOCKED_LIVE_COMMIT = "8b06977"
USER_AGENT = "MartialSystemsResearch/white_river_fall_creek_gap"
NWIS_DV_URL = (
    "https://waterservices.usgs.gov/nwis/dv/?format=json&sites={site}"
    "&startDT={start}&endDT={end}&parameterCd=00060&siteStatus=all"
)
