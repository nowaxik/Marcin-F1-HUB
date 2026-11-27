"""Shareable routes and race statistics shared by the hub screens."""
from decimal import Decimal, InvalidOperation
from urllib.parse import urlencode
import re

from domain import safe_int

PAGES = {"start": "Start", "weekend": "Weekend", "kalendarz": "Kalendarz",
         "wyniki": "Wyniki", "klasyfikacje": "Klasyfikacje", "kierowcy": "Kierowcy"}


def identifier(value):
    return value if isinstance(value, str) and re.fullmatch(r"[a-zA-Z0-9_-]{1,80}", value) else ""


def route_url(base, page, season, **selection):
    return f"{base or ''}?{urlencode(dict(widok=page, sezon=season, **selection))}"


def race_index(schedule, requested_round, default):
    return next((i for i, race in enumerate(schedule) if str(race.get("round")) == requested_round), default)


def race_position(value):
    number = safe_int(value)
    return number if number > 0 else None


def points_text(value):
    if value is None or value == "":
        return None
    try:
        points = Decimal(str(value))
    except InvalidOperation:
        return None
    return str(value) if points.is_finite() and points >= 0 else None


def race_delta(row):
    start = race_position(row.get("grid"))
    finish = race_position(row.get("position"))
    if start and finish and row.get("classified"):
        return start - finish
    return None


def weekend_stats(race_rows, qualifying_rows):
    pole = next((row for row in qualifying_rows if race_position(row.get("position")) == 1
                 and not row.get("status")), None)
    podium = sorted((row for row in race_rows if row.get("classified")
                     and race_position(row.get("position")) in (1, 2, 3)),
                    key=lambda row: race_position(row["position"]))
    gains = [(row, race_delta(row)) for row in race_rows]
    best = max((delta for _, delta in gains if delta is not None), default=0)
    movers = [row for row, delta in gains if best > 0 and delta == best]
    return pole, podium, movers, best
