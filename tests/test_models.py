import json
from datetime import date
from pathlib import Path

import pytest
from pydantic import ValidationError

from lineups.models import CompetitionResponse, MatchesResponse

# tests/fixtures/, found relative to this file, so it works from any folder.
# __file__ = this file's path, .parent = its folder, / joins path parts.
FIXTURES = Path(__file__).parent / "fixtures"


def load(name: str) -> dict:
    """Read a saved API response and turn the JSON text into a Python dict."""
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_parses_matchday_fixture() -> None:
    # Arrange + Act: validate the raw dict against our model.
    # model_validate checks every field and builds a MatchesResponse object.
    response = MatchesResponse.model_validate(load("matchday_sample.json"))

    # Assert: the important values arrived with the right names and types.
    assert len(response.matches) == 10  # a matchday has 10 matches
    first = response.matches[0]
    assert first.matchday == 16
    assert first.home_team.short_name == "Elche"  # JSON "shortName" -> short_name
    assert first.away_team.short_name == "Sevilla FC"
    assert first.status == "TIMED"
    assert first.utc_date.year == 2026  # .year only works if it became a datetime


def test_parses_season_fixture() -> None:
    # All 380 matches of the season: if any one has an unexpected shape, this fails.
    response = MatchesResponse.model_validate(load("season_matches_sample.json"))

    assert len(response.matches) == 380


def test_parses_competition_fixture() -> None:
    response = CompetitionResponse.model_validate(load("competition_sample.json"))

    # "2026-08-16" (text) became a real date, which season_string() will use.
    assert response.current_season.start_date == date(2026, 8, 16)
    assert response.current_season.current_matchday == 23


def test_missing_field_gives_clear_error() -> None:
    # Simulate a broken API response: remove the home team from the first match.
    data = load("matchday_sample.json")
    del data["matches"][0]["homeTeam"]

    # The code inside this block MUST raise ValidationError mentioning "homeTeam".
    # If it raises nothing, the test fails.
    with pytest.raises(ValidationError, match="homeTeam"):
        MatchesResponse.model_validate(data)
