Yes, it's a real bug, and it reproduced 3 of 3 times. The 03:30 isn't random. 8 March 2026 is spring-forward day in Toronto, when clocks jump from 02:00 to 03:00, so 02:30 doesn't exist that day.

`local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone to the typed time without checking that it exists. The nonexistent 02:30 gets the old winter offset, is stored as 07:30 UTC, and displays as 03:30. The form returns a normal redirect with no warning, so the user never learns their input was changed. The night's duration also comes out an hour shorter than they'd expect.

I marked it `confirmed` with Expected set to "Not specified". No requirement or story covers a time that falls in a DST gap. S-114 only covers nudge times across DST. Whether to reject the input or accept it and tell the user the time was adjusted is product's call. I wrote that question into the report. It also applies to the ambiguous 01:30 in the autumn fall-back, and to CSV import, which I didn't test.

I wrote `repro.py` so it counts either of two outcomes as fixed: the input is rejected with a 4xx and nothing is saved, or the diary shows 02:30 as typed. It exits 1 today and 0 once either outcome happens. Product may pick only one, in which case the script can be narrowed.

I created three files, all under the gitignored `bugs/`:
- `bugs/D-1-dst-gap-bedtime-shifted/repro.py`
- `bugs/D-1-dst-gap-bedtime-shifted/report.md`
- `bugs/ledger.md`, with a new D-1 row. It had no earlier rows to check for duplicates.

I didn't file a ticket, because that changes something the team sees. To file it, run:

`/nightjar-qa:file-bug bugs/D-1-dst-gap-bedtime-shifted`