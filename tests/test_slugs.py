import pytest

from lineups.slugs import season_string, team_slug


def test_season_string():
    assert season_string(2026) == "26-27"
    assert season_string(2099) == "99-00"


# shortName from football-data.org -> slug used in jornadaperfecta URLs.
# Checked by hand against real lineup articles (season 26-27).
@pytest.mark.parametrize(
    ("short_name", "expected"),
    [
        # Automatic rule: lowercase, no accents, spaces -> hyphens
        ("Alavés", "alaves"),
        ("Athletic", "athletic"),
        ("Celta", "celta"),
        ("Deportivo", "deportivo"),
        ("Elche", "elche"),
        ("Espanyol", "espanyol"),
        ("Getafe", "getafe"),
        ("Levante", "levante"),
        ("Málaga", "malaga"),
        ("Osasuna", "osasuna"),
        ("Rayo Vallecano", "rayo-vallecano"),
        ("Real Madrid", "real-madrid"),
        ("Real Sociedad", "real-sociedad"),
        ("Valencia", "valencia"),
        ("Villarreal", "villarreal"),
        # Exceptions
        ("Atleti", "atletico"),
        ("Barça", "barcelona"),
        ("Real Betis", "betis"),
        ("Santander", "racing"),
        ("Sevilla FC", "sevilla"),
    ],
)
def test_team_slug(short_name: str, expected: str) -> None:
    assert team_slug(short_name) == expected
