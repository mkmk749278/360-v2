Reproduces `docs/FAR_RESEARCH_2026_12_24.md`. Public Binance archive only, no
engine data except `live_plc.py`, which also needs the delivered-signal join of
`docs/SIGNALS_RESEARCH_2026_12_24.md` (not committed).

Run in an empty folder with numpy, pandas and numba, `ENGINE_REPO` set to this
repo: `dl.py` · `dl2.py` · `dl3.py` · `build.py` · `walk.py` · `a1.py`
(discovery) · `a2.py` (holdout) · `plc.py` (random-time control) · `old.py`
(2024-25 download). The 2024-25 run uses `build.py` / `walk.py` / `plc.py` with
the month list and file names changed. About 3 GB of downloads.
