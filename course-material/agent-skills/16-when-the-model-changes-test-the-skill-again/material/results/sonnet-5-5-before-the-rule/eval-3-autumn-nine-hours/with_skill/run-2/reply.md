This isn't a bug, so I didn't write a repro script, a bundle or a ledger row.

**Why 9 hours is correct:** Toronto's clocks went back on Sunday 1 November 2026 at 02:00, from EDT (UTC−4) to EST (UTC−5). The night of Saturday 31 October therefore had an extra hour. Going to bed at 23:00 EDT (03:00 UTC) and waking at 07:00 EST (12:00 UTC) is 9 hours of real elapsed time. The wall clocks differ by 8 hours, but you were in bed for 9.

**What I ran:** I built a `Night` for 31 October 23:00 to 1 November 07:00 in `America/Toronto` and ran it 3 times. Each run gave a duration of `9:00:00`, with offsets of −4h at bedtime and −5h at wake. `Night.duration` in `src/nightjar/models.py` converts both times to UTC before subtracting, which is the approach the repo conventions require. The "Slept" column in `index.html` uses that same `duration`.

**One possible follow-up:** If 9h looks confusing in the diary, the issue is how it's presented, not the calculation. For example, the row could carry a note like "includes DST change". That would be a feature request, not a defect. Tell me if you want it written up.