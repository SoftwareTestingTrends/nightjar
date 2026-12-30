# Solutions: Meet NightJar

## Easy: quiet hours that start at 22:15

The nudge **is** silent, and the panel says "Delivered silently (quiet hours)." The quiet hours include the minute when they start, so a nudge at exactly 22:15 is inside them. If you set the start to 22:16, the nudge isn't silent.

Story S-114 doesn't say what should happen at the exact start, so this is a good question for the product owner.

If the panel asks you to log more nights, import the sample diary first.

## Medium: find the evening of a late bedtime

This is the row in the file:

```text
2026-03-01T00:25:00-05:00,2026-03-01T08:30:00-05:00,America/Toronto,"Dinner with friends, home late."
```

The bedtime is 00:25 on Sunday 1 March. Go back 12 hours, and you get 12:25 on Saturday 28 February. So the row belongs to Saturday evening, which also fits the note. The diary shows:

| Night of | Bed | Up | Slept |
|---|---|---|---|
| Sat 28 Feb | 00:25 | 08:30 | 8h 05m |

## Hard: get past the claims check

```text
$ uv run python -c "from nightjar.claims import check_text; print(check_text('NightJar ends sleepless nights forever.'))"
[]
```

The empty list means that the check found nothing wrong, although the sentence promises a cure. When I wrote "NightJar ends insomnia", the check caught it, because "insomnia" is in the register.

So the check only finds words that somebody has already added to the register. A person still has to read new text for promises that use other words.

## Recap

- **Sam goes to bed at 00:15 on a Sunday. Which night does it belong to?** Saturday night. NightJar goes back 12 hours from the bedtime and uses that date.
- **Why is Sam's sleep on 8 March an hour shorter than it looks?** Toronto's clocks went forward that night. From 00:15 to 08:20 looks like 8 hours and 5 minutes, but Sam slept for 7 hours and 5 minutes.
- **What can the claims check miss?** A medical promise in words that aren't in the register.
