"""Story S-116: weekly sleep summary. Test ids (T-116-n) are listed in docs/traceability.md.

Test-first: there is no code yet. These tests assume this interface (change the
tests only if the design review picks a different one, and say so):

    nightjar.summary.weekly_summary(user, nights, now) -> WeeklySummary
        .nights_logged: int
        .average_asleep: str | None   # "7 h 25 min"
        .usual_bedtime: time | None
        .message: str | None          # the AC5 sentence when there are too few nights

The module is skipped until it exists, so `make test` stays green meanwhile.
"""

from datetime import UTC, datetime, timedelta
from datetime import time as clock_time
from zoneinfo import ZoneInfo

import pytest
from builders import LONDON, TORONTO, night

from nightjar.claims import check_text
from nightjar.models import Night, User

summary_module = pytest.importorskip("nightjar.summary")
weekly_summary = summary_module.weekly_summary

TORONTO_TZ = ZoneInfo(TORONTO)
# Friday 20 March 2026, noon in Toronto. The window is nights of 13..19 March.
NOW = datetime(2026, 3, 20, 12, 0, tzinfo=TORONTO_TZ)
NOT_ENOUGH = "Log at least 3 nights this week to see your summary."


def user(tz: str = TORONTO) -> User:
    return User(name="Sam", timezone=tz)


def week(bedtime: str = "23:00", hours: float = 8, days=range(13, 20)) -> list[Night]:
    return [night(f"2026-03-{d:02d}", bedtime, hours=hours) for d in days]


def real_night(bed: datetime, wake: datetime, tz: str) -> Night:
    """A night with explicit instants (the `night` builder adds wall-clock hours)."""
    return Night(bedtime=bed, wake_time=wake, timezone=tz)


# AC1: seven nights before today, by "night of" date, in the user's current zone
def test_T_116_1_window_is_the_seven_nights_before_today():
    nights = week()
    nights += [night("2026-03-12", "23:00"), night("2026-03-20", "23:00")]  # both outside
    assert weekly_summary(user(), nights, NOW).nights_logged == 7


def test_T_116_1_oldest_and_newest_nights_are_included():
    nights = [
        night("2026-03-13", "23:00"),
        night("2026-03-19", "23:00"),
        night("2026-03-16", "23:00"),
    ]
    assert weekly_summary(user(), nights, NOW).nights_logged == 3


def test_T_116_1_night_of_today_and_eight_days_ago_are_excluded():
    nights = week(days=[14, 15]) + [night("2026-03-20", "23:00"), night("2026-03-12", "23:00")]
    result = weekly_summary(user(), nights, NOW)
    assert result.nights_logged == 2
    assert result.average_asleep is None


def test_T_116_1_after_midnight_bedtime_counts_for_the_evening_before():
    # 00:15 on Saturday 14 March is Friday 13 March night: inside the window.
    nights = week(days=[15, 16]) + [night("2026-03-13", "00:15")]
    assert weekly_summary(user(), nights, NOW).nights_logged == 3


def test_T_116_1_after_midnight_bedtime_of_the_night_before_the_window_is_out():
    # 00:15 on Friday 13 March is Thursday 12 March night: outside the window.
    nights = week(days=[15, 16]) + [night("2026-03-12", "00:15")]
    assert weekly_summary(user(), nights, NOW).nights_logged == 2


def test_T_116_1_after_midnight_bedtime_tonight_is_not_last_night():
    # 00:15 on Saturday 21 March is the night of Friday 20 March (today): outside.
    nights = week(days=[15, 16]) + [night("2026-03-20", "00:15")]
    assert weekly_summary(user(), nights, NOW).nights_logged == 2


def test_T_116_1_today_follows_the_users_current_zone():
    # 02:00 UTC on 21 March is still 20 March 22:00 in Toronto: the window ends 19 March.
    now = datetime(2026, 3, 21, 2, 0, tzinfo=UTC)
    nights = week(days=[17, 18]) + [night("2026-03-19", "23:00")]
    assert weekly_summary(user(TORONTO), nights, now).nights_logged == 3
    # The same instant in London is 21 March: the window is 14..20 March, so the
    # night of the 13th drops out and the night of the 20th is in.
    nights = [
        night("2026-03-13", "23:00"),
        night("2026-03-20", "23:00"),
        night("2026-03-18", "23:00"),
    ]
    assert weekly_summary(user(LONDON), nights, now).nights_logged == 2


# AC2: shows count, average time asleep, usual bedtime
def test_T_116_2_shows_count_average_and_usual_bedtime():
    result = weekly_summary(user(), week("23:00", hours=7.5), NOW)
    assert result.nights_logged == 7
    assert result.average_asleep == "7 h 30 min"
    assert result.usual_bedtime == clock_time(23, 0)


def test_T_116_2_count_is_nights_logged_not_days_in_window():
    result = weekly_summary(user(), week(days=[13, 15, 19]), NOW)
    assert result.nights_logged == 3
    assert result.average_asleep == "8 h 00 min"


# AC3: mean duration, hours and minutes, nearest 5 minutes
def test_T_116_3_average_is_the_mean_of_durations():
    nights = [
        night("2026-03-13", "23:00", hours=6),
        night("2026-03-14", "23:00", hours=7),
        night("2026-03-15", "23:00", hours=9),
    ]
    assert weekly_summary(user(), nights, NOW).average_asleep == "7 h 20 min"  # 440 min


@pytest.mark.parametrize(
    ("minutes", "expected"),
    [
        (445, "7 h 25 min"),  # exact multiple of 5
        (446, "7 h 25 min"),  # rounds down
        (447, "7 h 25 min"),
        (448, "7 h 30 min"),  # rounds up
        (449, "7 h 30 min"),
    ],
)
def test_T_116_3_rounds_to_the_nearest_five_minutes(minutes, expected):
    nights = [night(f"2026-03-{d}", "23:00", hours=minutes / 60) for d in (13, 14, 15)]
    assert weekly_summary(user(), nights, NOW).average_asleep == expected


def test_T_116_3_rounding_can_carry_into_the_next_hour():
    nights = [night(f"2026-03-{d}", "23:00", hours=(7 * 60 + 58) / 60) for d in (13, 14, 15)]
    assert weekly_summary(user(), nights, NOW).average_asleep == "8 h 00 min"


def test_T_116_3_minutes_are_always_two_digits():
    nights = [night(f"2026-03-{d}", "23:00", hours=7 + 5 / 60) for d in (13, 14, 15)]
    assert weekly_summary(user(), nights, NOW).average_asleep == "7 h 05 min"


# AC4: median local bedtime, each night in its own zone, across midnight
def test_T_116_4_usual_bedtime_is_the_median():
    nights = [
        night("2026-03-13", "22:00"),
        night("2026-03-14", "23:00"),
        night("2026-03-15", "23:45"),
    ]
    assert weekly_summary(user(), nights, NOW).usual_bedtime == clock_time(23, 0)


def test_T_116_4_bedtimes_either_side_of_midnight_are_one_hour_apart():
    nights = [
        night("2026-03-13", "23:30"),
        night("2026-03-14", "00:30"),
        night("2026-03-15", "23:30"),
        night("2026-03-16", "00:30"),
    ]
    # Median of 690, 690, 750, 750 minutes since noon is 720: midnight, not 12:00.
    assert weekly_summary(user(), nights, NOW).usual_bedtime == clock_time(0, 0)


def test_T_116_4_majority_after_midnight_gives_an_after_midnight_median():
    nights = [
        night("2026-03-13", "23:30"),
        night("2026-03-14", "00:30"),
        night("2026-03-15", "00:45"),
    ]
    assert weekly_summary(user(), nights, NOW).usual_bedtime == clock_time(0, 30)


def test_T_116_4_each_night_is_read_in_its_own_time_zone():
    # 23:00 London is 18:00/19:00 Toronto; reading in Toronto would give a wrong median.
    nights = [
        night("2026-03-13", "23:00", tz=LONDON),
        night("2026-03-14", "23:00", tz=LONDON),
        night("2026-03-15", "23:00", tz=TORONTO),
    ]
    assert weekly_summary(user(TORONTO), nights, NOW).usual_bedtime == clock_time(23, 0)


def test_T_116_4_zone_of_the_night_not_the_current_zone_is_used():
    assert weekly_summary(user(LONDON), week("23:00"), NOW).usual_bedtime == clock_time(23, 0)


def test_T_116_4_works_with_only_three_nights_unlike_the_nudge():
    # usual_bedtime() needs 7 nights for the nudge; the summary needs only 3.
    nights = week("22:30", days=[13, 14, 15])
    assert weekly_summary(user(), nights, NOW).usual_bedtime == clock_time(22, 30)


# AC5: fewer than 3 nights -> no figures, fixed sentence
@pytest.mark.parametrize("count", [0, 1, 2])
def test_T_116_5_fewer_than_three_nights_shows_only_the_message(count):
    result = weekly_summary(user(), week(days=range(13, 13 + count)), NOW)
    assert result.message == NOT_ENOUGH
    assert result.average_asleep is None
    assert result.usual_bedtime is None


def test_T_116_5_three_nights_is_enough():
    result = weekly_summary(user(), week(days=[13, 14, 15]), NOW)
    assert result.message is None
    assert result.average_asleep is not None
    assert result.usual_bedtime is not None


def test_T_116_5_only_nights_inside_the_window_count_toward_the_minimum():
    old = [night(f"2026-03-{d:02d}", "23:00") for d in (1, 2, 3, 4, 5)]
    result = weekly_summary(user(), old + week(days=[13, 14]), NOW)
    assert result.message == NOT_ENOUGH


# AC6: wording passes the claims check
def test_T_116_6_message_and_figures_pass_the_claims_check():
    short = weekly_summary(user(), week(days=[13]), NOW)
    full = weekly_summary(user(), week(), NOW)
    for result in (short, full):
        parts = (result.message, result.average_asleep, result.usual_bedtime)
        assert check_text(" ".join(str(p) for p in parts if p)) == []


# NFR: durations are real elapsed time across DST
def test_T_116_nfr_spring_forward_night_is_an_hour_shorter():
    # Toronto clocks go forward at 02:00 on 8 March 2026: 23:00 -> 07:00 is 7 real hours.
    bed = datetime(2026, 3, 7, 23, 0, tzinfo=TORONTO_TZ)
    wake = datetime(2026, 3, 8, 7, 0, tzinfo=TORONTO_TZ)
    short_night = real_night(bed, wake, TORONTO)
    assert short_night.duration == timedelta(hours=7)
    others = [night("2026-03-08", "23:00", hours=8), night("2026-03-09", "23:00", hours=8)]
    now = datetime(2026, 3, 10, 12, 0, tzinfo=TORONTO_TZ)
    # (7 + 8 + 8) / 3 = 7 h 40 min. Wall-clock maths would give 8 h 00 min.
    assert weekly_summary(user(), [short_night, *others], now).average_asleep == "7 h 40 min"


def test_T_116_nfr_fall_back_night_is_an_hour_longer():
    # London clocks go back at 02:00 on 25 October 2026: 23:00 -> 07:00 is 9 real hours.
    london = ZoneInfo(LONDON)
    bed = datetime(2026, 10, 24, 23, 0, tzinfo=london)
    wake = datetime(2026, 10, 25, 7, 0, tzinfo=london)
    long_night = real_night(bed, wake, LONDON)
    assert long_night.duration == timedelta(hours=9)
    others = [
        night("2026-10-22", "23:00", tz=LONDON, hours=8),
        night("2026-10-23", "23:00", tz=LONDON, hours=8),
    ]
    now = datetime(2026, 10, 26, 12, 0, tzinfo=london)
    # (9 + 8 + 8) / 3 = 8 h 20 min. Wall-clock maths would give 8 h 00 min.
    assert weekly_summary(user(LONDON), [long_night, *others], now).average_asleep == "8 h 20 min"
