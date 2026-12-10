Rechecked 2026-12-07: still reproduces. Importing the same 2-night CSV twice stores 4 nights (expected 2). The repro exited 1 on 3 of 3 runs.

Repro: `uv run python bugs/D-1-csv-reimport-duplicates/repro.py`
