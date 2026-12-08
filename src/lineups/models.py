"""Pydantic models for the football-data.org API responses we use"""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class ApiModel(BaseModel):
    """
    Base class: reads the API's camelCase keys into snake_case fields.
    """

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)


class Team(ApiModel):
    id: int
    name: str
    short_name: str  # filled from the JSON key "shortName"
    tla: str


class Match(ApiModel):
    id: int
    utc_date: datetime
    status: str
    matchday: int
    home_team: Team
    away_team: Team


class MatchesResponse(ApiModel):
    matches: list[Match]


class Season(ApiModel):
    start_date: date
    current_matchday: int


class CompetitionResponse(ApiModel):
    current_season: Season
