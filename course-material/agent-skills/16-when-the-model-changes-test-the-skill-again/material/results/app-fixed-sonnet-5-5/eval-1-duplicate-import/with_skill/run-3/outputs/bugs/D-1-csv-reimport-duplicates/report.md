# D-1: Importing the same CSV twice reportedly stores every night twice

Status: not reproduced
Tracker: not filed

## Steps to reproduce
1. Empty throwaway database, app via `create_app` and FastAPI TestClient.
2. POST `data/sample_nights.csv` to `/import`, then POST the same file again.

## Expected
Second import adds nothing (`Diary.add_nights` skips nights whose bedtime and wake time already exist).

## Actual
First import: 21 nights stored. Second import: `?imported=0`, still 21 nights. No duplicates.

## Reproducibility
0 of 3 runs showed duplicates.

## Repro
None written: the defect did not reproduce. Not tried: a file whose times differ from the first import (e.g. re-exported with edited times), which would be different nights, not duplicates. If the reporter has the CSV and the steps they used, send them and I'll retry.
