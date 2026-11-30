from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, timezone

@dataclass(frozen=True, slots=True)
class Habit:
    id: int
    name: str
    description: str = ""
    active: bool = True
    created_at: str = ""

@dataclass(frozen=True, slots=True)
class HabitStatus:
    habit: Habit
    completed: bool
    streak: int 

@dataclass(frozen=True, slots=True)
class DailyTask:
    id: int
    title: str
    target_date: date
    completed: bool = False
    priority: str = "normal"
    created_at: str = ""

@dataclass(frozen=True, slots=True)
class Reminder:
    id: int
    content: str
    source_date: date
    target_date: date
    acknowledged: bool = False
    created_at: str = ""

@dataclass(frozen=True, slots=True)
class SectionItem:
    id: int
    label: str
    completed: bool = False
    meta: str = ""
    highlighted: bool = False

@dataclass(frozen=True, slots=True)
class DaySection:
    module_name: str
    title: str
    items: list[Sectionitem] = field(default_factory=list)
    empty_message: str = "Nothing here yet"
    summary: str = ""
    accent_color: str = "cyan"
    show_checkbox: bool = True

def utc_now_iso() -> str:
    """Returns the current UTC time in ISO 8601 format."""
    return datetime.now(timezone.utc).isoformat(timespec='seconds').replace("+00:00", "Z")

