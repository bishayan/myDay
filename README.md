# myDay

A modular, upgradable personal daily companion in Python for tracking **daily habits**, **daily tasks**, and **next-day reminders**—built step by step with clean architecture and local SQLite storage.

> [!NOTE]
> **Project Status:** Currently at **Step 2 of 6** (Foundation Complete). The packaging setup, pure domain models/date parser, configuration, and SQLite database gatekeeper are implemented. Feature modules, core orchestration, and the CLI are planned next.

---

## What Has Been Built So Far

| Step | Layer | Files Implemented | Status |
| --- | --- | --- | --- |
| **Step 0** | Project & Environment | [`pyproject.toml`](pyproject.toml), [`uv.lock`](uv.lock), [`src/myday/__init__.py`](src/myday/__init__.py) | Done |
| **Step 1** | Domain Models & Dates | [`src/myday/domain/models.py`](src/myday/domain/models.py), [`src/myday/domain/dates.py`](src/myday/domain/dates.py) | Done |
| **Step 2** | Config & SQLite Storage | [`src/myday/config.py`](src/myday/config.py), [`src/myday/storage/db.py`](src/myday/storage/db.py), [`src/myday/storage/__init__.py`](src/myday/storage/__init__.py) | Done |
| **Step 3** | First Vertical Slice (`habits`) | `src/myday/modules/habits/` + `tests/` | Planned |
| **Step 4** | Plugin Contract & Orchestrator | `src/myday/modules/base.py`, `registry.py`, `core/app.py` | Planned |
| **Step 5** | `reminders` & `tasks` Modules | `src/myday/modules/reminders/`, `src/myday/modules/tasks/` | Planned |
| **Step 6** | Terminal Dashboard (`Typer` + `Rich`) | `src/myday/cli/` + updated `[project.scripts]` | Planned |

---

## Current Repository Layout

```text
myDay/
├── pyproject.toml                 # Project metadata, dependencies (typer, rich, pytest), build setup
├── uv.lock                        # Locked package versions managed by uv
├── README.md                      # You are here
├── docs/                          # Complete beginner documentation & architectural plan
│   └── README.md                  # Singular navigational hub for all guides
├── src/myday/
│   ├── __init__.py                # Package root (starter main entrypoint)
│   ├── config.py                  # XDG / MYDAY_DB_PATH resolution & AppConfig
│   ├── domain/
│   │   ├── models.py              # Habit, HabitStatus, DailyTasks, Reminders, Sectionitem, DaySection, utc_now_iso
│   │   └── dates.py               # parse_day() helper ("today", "tomorrow", "yesterday", ISO dates)
│   └── storage/
│       ├── __init__.py            # Re-exports Database and Migration
│       └── db.py                  # SQLite connection context manager & per-module migration runner
└── tests/                         # Ready for unit & integration tests (Step 3+)
```

---

## Documentation Hub

Everything a beginner needs to understand how `myDay` works, why every folder and file exists, and how the remaining steps will be built lives in **[`docs/README.md`](docs/README.md)**.

Start there for the full guided walkthrough:
- **[Beginner Documentation Hub (`docs/README.md`)](docs/README.md)** — Central index and reading order
- **[01 — Big Picture & Architecture](docs/01-big-picture-and-architecture.md)** — Design philosophy, jargon buster, and system diagrams
- **[02 — Step 0: Project Setup](docs/02-step0-project-setup.md)** — How `uv init --package`, `pyproject.toml`, and `src/` layout work
- **[03 — Step 1: Domain Models & Dates](docs/03-step1-domain-models-and-dates.md)** — Deep dive into `models.py` and `dates.py`
- **[04 — Step 2: Config & SQLite Storage](docs/04-step2-config-and-storage.md)** — Deep dive into `config.py` and `storage/db.py`
- **[05 — Architectural Build Plan (Steps 3–6)](docs/05-roadmap-steps-3-to-6.md)** — How the rest of `myDay` will be built and upgraded safely

---

## Environment Setup

```bash
# Sync dependencies into .venv
uv sync
```
