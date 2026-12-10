**This isn't a bug, so I haven't written a repro or a bundle.**

2:30 a.m. on 8 March 2026 doesn't exist in America/Toronto. That night clocks jump from 02:00 straight to 03:00, so the local times 02:00–02:59 are skipped.

I reproduced what you saw against a throwaway database. The form value `2026-03-08T02:30` in America/Toronto is stored and read back as `2026-03-08T03:30:00-04:00`. The conversion is correct:

- `local_input_to_aware` (`src/nightjar/diary.py:151`) attaches the zone to the time you typed.
- The 02:30 you typed resolves to 02:30 at the pre-change EST offset (-05:00). That is 07:30 UTC.
- 07:30 UTC is 03:30 in Toronto once the clocks have moved to EDT (-04:00).

The instant is the standard resolution of a skipped time, and Night's UTC-based duration maths stays correct. No requirement in `docs/` or S-114 says what to do with a skipped local time.

There is a smaller gap you may want to raise as a product question. The page changes 02:30 to 03:30 without telling the user. If you want it to either reject skipped times or show a notice like "that time doesn't exist that night, so we recorded 03:30", that would be a new requirement. I can write that up as a story or test case if you'd like.

I didn't add a ledger row. The ledger statuses in `docs/bug-bundles.md` only cover defects, and this isn't one.