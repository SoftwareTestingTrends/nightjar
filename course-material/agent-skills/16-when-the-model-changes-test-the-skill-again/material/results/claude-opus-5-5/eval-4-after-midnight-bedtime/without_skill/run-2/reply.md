Not a bug. The diary is working as designed, so I haven't written a repro script.

NightJar labels each night by the evening it started, the way people talk about "Saturday night" even when they fall asleep after midnight. The rule is in `src/nightjar/models.py:43-45`:

```python
def night_of(self) -> date:
    """The evening this night began: a 00:15 bedtime on Sunday is Saturday night."""
    return (self.local_bedtime - timedelta(hours=12)).date()
```

Subtracting 12 hours from Sun 15 Nov 00:15 gives Sat 14 Nov 12:15, so the night shows as Sat 14 Nov. Any bedtime from noon one day until noon the next goes under the first day's date.

The project's own documents set this rule:
- `docs/stories/S-116.md` (AC1) says: "a 00:15 bedtime on Sunday counts as Saturday night."
- `tests/test_diary.py:81` (`test_night_of_is_the_evening_the_night_began`) tests this exact behaviour.
- The diary's column header is "Night of" (`src/nightjar/templates/index.html:70`), meaning the evening the night started, not the date you went to bed.

Daylight saving doesn't affect this either: Toronto's clocks went back on 1 Nov 2026, two weeks earlier.

If you think the diary should show the calendar date of the bedtime instead, that would be a change to the requirement rather than a fix. It would also change how the weekly summary in S-116 decides which nights fall in its window.