"""S-116 on the home page. Assumes `GET /` renders `data-testid="weekly-summary"` above the diary.

Skipped until the summary module exists (see tests/test_summary.py).
"""

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest
from fastapi.testclient import TestClient

pytest.importorskip("nightjar.summary")

from nightjar.coach import MockCoach  # noqa: E402
from nightjar.diary import Diary  # noqa: E402
from nightjar.web import create_app  # noqa: E402

SAMPLE_CSV = Path(__file__).parents[1] / "data" / "sample_nights.csv"
NOON_IN_TORONTO = datetime(2026, 3, 20, 12, 0, tzinfo=ZoneInfo("America/Toronto"))


@pytest.fixture
def client(tmp_path):
    app = create_app(
        diary=Diary(tmp_path / "test.db"),
        coach=MockCoach(),
        clock=lambda: NOON_IN_TORONTO,
        trace_path=tmp_path / "coach.jsonl",
    )
    return TestClient(app)


def test_T_116_5_api_empty_diary_shows_the_log_more_nights_message(client):
    page = client.get("/")
    assert 'data-testid="weekly-summary"' in page.text
    assert "Log at least 3 nights this week to see your summary." in page.text


def test_T_116_nfr_api_summary_sits_above_the_diary(client):
    page = client.get("/").text
    assert page.index('data-testid="weekly-summary"') < page.index('data-testid="diary-table"')
