# laliga-lineups-serverless

A static website that shows, for the current La Liga matchday, links to the predicted
lineups of every match. It helps fantasy football players manage their team without
searching match by match.

A scheduled AWS Lambda function fetches the fixtures from
[football-data.org](https://www.football-data.org/), builds the lineup links, checks
that each article is published, and regenerates the page. Target cost: €0 per month.

> 🚧 Work in progress. The site does not run yet.

## Requirements

- Python 3.13
- [uv](https://docs.astral.sh/uv/)
- A free football-data.org API token

## Local setup

```bash
uv sync                      # create .venv and install dependencies
cp .env.example .env         # then put your token in .env
uv run pytest                # run the tests
uv run ruff check .          # lint
uv run ruff format --check . # check formatting
```

## Project layout

```
src/lineups/          application code (plain Python, no AWS except handler/publish)
src/lineups/sources/  one module per lineup website
src/lineups/templates Jinja2 templates (all user-facing text is in Spanish)
tests/                pytest tests, using saved fixtures (never the network)
scripts/              local helper scripts
```

## Lineup source

Links point to [jornadaperfecta.com](https://www.jornadaperfecta.com/). Current URL pattern:

```
https://www.jornadaperfecta.com/blog/alineaciones-{home}-{away}-j{N}-{season}/
```

Example: `alineaciones-sevilla-malaga-j15-26-27`.
