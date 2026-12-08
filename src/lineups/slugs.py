import unicodedata


def season_string(start_year: int) -> str:
    """
    Returns the season string
    (e.g. for 2026 start year -> 26-27)
    """
    start = start_year % 100  # Returns remainder
    end = (start_year + 1) % 100

    # return f"{start_year % 100:02d}-{(start_year + 1) % 100:02d}"
    return f"{start:02d}-{end:02d}"


SLUG_EXCEPTIONS: dict[str, str] = {
    # JSON : JornadaPerfecta
    "Atleti": "atletico",
    "Barça": "barcelona",
    "Real Betis": "betis",
    "Santander": "racing",
    "Sevilla FC": "sevilla",
}


def team_slug(short_name: str) -> str:
    """
    Turn the API's team name's shortName into the slug
    used in jornadaperfecta URLs.
    """

    # Return the exceptions
    if short_name in SLUG_EXCEPTIONS:
        return SLUG_EXCEPTIONS[short_name]

    # Remove accents: NFKD splits "á" into "a" + an accent mark
    decomposed = unicodedata.normalize("NFKD", short_name)
    # combining() is 0 for normal characters, so we keep only those.
    no_accents = "".join(c for c in decomposed if not unicodedata.combining(c))

    return "-".join(no_accents.lower().split())
