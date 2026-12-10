Yes, it's a bug, though the cause is the app's handling of the input rather than a display error. I reproduced it 3 of 3 times.

**What happens:** On 8 March 2026, Toronto clocks jump from 02:00 to 03:00, so 02:30 never happens that night. The app accepts the entry and shifts it to 03:30. `local_input_to_aware` in `src/nightjar/diary.py:151` reads 02:30 at the winter offset, which is the same instant as 03:30 summer time. So 03:30 is the correct local time for that instant, but the app never tells you it changed your entry.

**What should happen:** No requirement or story says. BR-07 only says the app should work through daylight-saving changes. So I recorded Expected as "Not specified" and added a question for product. They need to decide whether to reject the entry with an error, or accept it and say which time was used.

**Files written:**
- `bugs/D-1-dst-gap-bedtime-shifted/repro.py` exits 1 while the entry is silently shifted. It exits 0 once the entry is rejected with a `ValueError` or shown as entered. If product picks "accept and tell the user", the repro will need updating.
- `bugs/D-1-dst-gap-bedtime-shifted/report.md`
- `bugs/ledger.md` has a new row: D-1, `confirmed`, tracker `not filed`.

I didn't run `make test` or `make lint`, since no source or test code changed.

**Next step:** filing makes something visible to the team, so you need to run it: `/file-bug bugs/D-1-dst-gap-bedtime-shifted`