# Agent notes: white_river_fall_creek_gap

Public GitHub. MITNC-1.0. Question: Does lagged Fall Creek (Q) (plus Nora) beat Nora-only persistence at Indianapolis / Centerton on the same WY2019 to 2020 split?

Science lock: `962d503`. Yes at Indianapolis: 1,265 vs 1,450 vs 1,550 vs cited NWM 1,994. Nora-only loses to Indy persistence: Fall Creek, not more White River. Centerton 1,734 vs 1,795 is a weak yes. Eagle Creek still open. Do not restamp `962d503`.

Site: 03352500 FALL CREEK AT MILLERSVILLE, IN. 16TH STREET 03352875 is incomplete on this split. Noblesville 03349000 is the unused empty-00060 alternate.

Do not restamp NWM-error (`fa2e315` / `fbbe1fd`) or Anderson-Nora (`58859be` / `3dc52a8`). Cite their RMSEs. Do not download NWM. Do not edit rain-stage, Nora HAND, FIM, HWM, or map-completion. Do not invert Q to feet. Do not open a sixth raster tree. Do not invent a tributary. Hydrology gist only.

`fcgapforge/` GraphForge pin: no `p_sfha`, lag-1 locked, Fall Creek 00060 fetch-or-stop, no invented tributary, no NWM download.

## Verify

`python3 ~/agent_laws_verify_before_done/vbd_gate.py check --app-root . --claim-done`
