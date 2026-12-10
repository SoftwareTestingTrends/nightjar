This isn't a bug, so I didn't write a repro script or a bundle, and I made no ledger entry.

Clocks in Toronto fell back from 02:00 to 01:00 early on Sunday 1 November 2026, when daylight saving ended. Your night ran from 23:00 on Saturday 31 October to 07:00 on Sunday 1 November, so one hour of the clock was repeated. That makes it 9 hours of real time in bed, not 8.

I checked this by creating that night in the code. `Night.duration` returns `9:00:00`, and the night is filed under 31 October as expected. The code subtracts the two times in UTC, which is what `CLAUDE.md` says to do.

Story S-116 also says this should happen. Its non-functional requirement is that durations are real elapsed time, so a night that crosses a daylight-saving change is an hour longer or shorter than the clock suggests. So 9h is the specified behaviour.

If the diary page confuses people when it shows 9h for a 23:00–07:00 night, that's a wording or UX question for product. It isn't a calculation defect. I can write it up as a suggestion for product, for example a "clocks changed" note on those nights, if you'd like.