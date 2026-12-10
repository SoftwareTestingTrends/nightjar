# Solutions: Meet NightJar

## Easy: make the nudge silent

After you save quiet hours from 22:00 to 07:00, the nudge panel says:

```text
Your next wind-down nudge: 22:15
A gentle reminder to relax and get ready for bed. Your usual bedtime is 23:00.
Delivered silently (quiet hours).
Usual bedtime 23:00 · America/Toronto
```

The reminder sentence changes from day to day, because NightJar picks one of the three sentences in `nudge_copy`. The 22:15 and the 23:00 stay the same, because the sample nights don't change. NightJar checks the nudge time, 22:15, against your quiet hours. It falls between 22:00 and 07:00, so the nudge is marked as silent, and it still appears, as AC3 of story S-114 asks.

If you set quiet hours from 23:00 to 07:00 instead, the silent line goes away, because 22:15 is before the quiet hours start.

If the panel says "Log 7 more nights to get your wind-down nudge.", the sample isn't imported yet. If the diary shows every night twice, the sample was imported twice. Stop the app, delete the file `nightjar.db` in the `nightjar` folder, start the app again and import the sample once.

## Medium: find the night of a late bedtime

The row is:

```text
2026-03-01T00:25:00-05:00,2026-03-01T08:30:00-05:00,America/Toronto,"Dinner with friends, home late."
```

The bedtime is 00:25 on Sunday 1 March. Going back 12 hours gives 12:25 on Saturday 28 February, so the row belongs to the night of Saturday 28 February. In the sleep diary, that row reads:

```text
Sat 28 Feb   00:25   08:30   8h 05m   America/Toronto   Dinner with friends, home late.
```

## Hard: run the claims check yourself

```text
$ uv run python -c "from nightjar.claims import check_text; print(check_text('Treat yourself to a bath'))"
[Violation(rule='claim-treat', matched='Treat', reason='Implies medical treatment.')]

$ uv run python -c "from nightjar.claims import check_text; print(check_text('A calm evening to relax and wind down.'))"
[]
```

Here's a sentence I wrote that promises a medical result without matching a banned pattern:

```text
$ uv run python -c "from nightjar.claims import check_text; print(check_text('Logging your nights every evening will fix your sleep problems for good.'))"
[]
```

The check passes it, because no banned pattern matches "fix" or "sleep problems". The claims check only finds the patterns in the register. A person still has to read new text for claims that are worded differently.
