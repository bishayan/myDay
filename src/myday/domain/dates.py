from __future__ import annotations
from datetime import date, timedelta

def parse_day(value: str | None, *, default: date | None = None) -> date:
    #user doesnt type any date at all
    if value is None:
        return default if default is not None else date.today()

    #lower case and remove blank spaces
    normalized = value.strip().lower()
    today = date.today()

    if normalized == "today":
        return today
    if normalized == "tomorrow":
        return today + timedelta(days=1)
    if normalized == "yesterday":
        return today - timedelta(days=1)

    return date.fromisoformat(normalized)