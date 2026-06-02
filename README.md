# MinutesToAction

AI-powered meeting action tracker — paste your meeting notes, get structured action items, track status, and receive email reminders.

## What it does

Teams lose action items scattered across meeting notes, email threads, and chat. MinutesToAction centralizes the entire cycle:

1. Paste raw meeting notes
2. Claude AI extracts action items with owner, due date, and description
3. Review and save — edit anything the AI got wrong
4. Track status: Open → In Progress → Done
5. Get email reminders for upcoming and overdue items
6. Dashboard to filter and search across all meetings

## Implementation approach

This project was built spec-first using **OpenSpec** — a structured workflow where proposals, design decisions, and implementation tasks are written as spec artifacts before any code is written.

The v1 spec and all implementation tasks live in `openspec/`:

```
openspec/
  specs/                        # canonical capability specs (synced from changes)
    ai-extraction/
    action-item-dashboard/
    action-item-management/
    note-ingestion/
    reminder-service/
  changes/
    archive/
      2026-06-02-meeting-action-tracker/   # v1 change — proposal, design, tasks
```

Each capability has a spec describing its behavior, constraints, and data model. The design doc records all architecture decisions and trade-offs. New features follow the same workflow: propose → design → implement → archive.

## Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.11, FastAPI, SQLAlchemy, Alembic |
| Frontend | React 18, Vite |
| Database | SQLite (file-based; swap to PostgreSQL via connection string) |
| AI | Anthropic Claude API (tool use for structured extraction) |
| Scheduler | APScheduler (in-process, daily reminder job) |
| Reminders | SMTP (Gmail, SendGrid, or any provider) |

## Prerequisites

- Python 3.11+
- Node.js 18+
- An [Anthropic API key](https://console.anthropic.com/)

## Setup

```bash
# Install all dependencies
make install

# Copy env config and fill in your values
cp backend/.env.example backend/.env

# Run database migrations
make migrate
```

### Environment variables (`backend/.env`)

| Variable | Required | Description |
|---|---|---|
| `ANTHROPIC_API_KEY` | Yes | Claude API key for AI extraction |
| `DATABASE_URL` | No | Defaults to `sqlite:///./minutes_to_action.db` |
| `SMTP_HOST` | For reminders | e.g. `smtp.gmail.com` |
| `SMTP_PORT` | For reminders | e.g. `587` |
| `SMTP_USER` | For reminders | Your email address |
| `SMTP_PASSWORD` | For reminders | App password (not your login password) |
| `SMTP_FROM` | For reminders | Sender address |
| `SMTP_USE_TLS` | No | Defaults to `true` |
| `REMINDER_INTERVAL_HOURS` | No | Defaults to `24` (daily) |
| `APP_BASE_URL` | No | Base URL for links in reminder emails |

## Running

```bash
# Development (backend :8000, frontend :5173)
make dev

# Or start separately:
cd backend && uvicorn app.main:app --reload --port 8000
cd frontend && npm run dev
```

Open http://localhost:5173. The frontend shows a connection error banner if the backend is not running.

```bash
# Production
make prod   # builds frontend, serves everything from :8000
```

## Tests

```bash
make test
# or
cd backend && python -m pytest tests/ -v
```

26 unit tests covering extraction, action item management, and reminders.

## Key files

```
backend/
  app/
    main.py                   # FastAPI app, CORS, scheduler lifespan
    models.py                 # Meeting, ActionItem, ReminderLog models
    services/
      extraction.py           # Claude API tool-use extraction
      reminders.py            # SMTP reminder job
  alembic/                    # DB migrations
frontend/
  src/
    pages/
      Dashboard.jsx           # Main dashboard — filters, search, status
      ImportMeeting.jsx       # Notes → extraction review flow
```

## Design decisions

- **FastAPI + React**: Async-friendly backend for non-blocking AI calls; minimal frontend boilerplate via Vite.
- **SQLite default**: Zero-config for local/small-team use. Switch to PostgreSQL by changing `DATABASE_URL` — no code changes needed.
- **Claude tool use**: Structured JSON output via tool use avoids brittle regex parsing of freeform notes.
- **APScheduler in-process**: No external queue or worker needed for daily reminder checks.
- **SMTP reminders**: Provider-agnostic; works with Gmail, SendGrid, Mailgun via standard env config.

Full rationale and alternatives considered are in `openspec/changes/archive/2026-06-02-meeting-action-tracker/design.md`.
