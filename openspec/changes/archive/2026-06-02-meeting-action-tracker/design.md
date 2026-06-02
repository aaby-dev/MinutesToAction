## Context

This is a greenfield web application. There is no existing system to migrate from. The target users are teams that run recurring meetings and lose track of action items across notes, email threads, and chat. The app must be lightweight — minimal setup, no heavy infrastructure, easy to self-host or run locally.

Key constraints:
- Single developer or small team building and maintaining it
- Must not require complex infrastructure (no Kafka, no microservices)
- AI extraction via Claude API (Anthropic)
- Reminders delivered via email (SMTP) or in-app notifications

## Goals / Non-Goals

**Goals:**
- Accept raw meeting notes and extract structured action items via AI
- Persist action items with owner, due date, and status
- Allow status transitions: Open → In Progress → Done
- Send reminders for open/in-progress items nearing or past due date
- Provide a simple dashboard to view/filter action items

**Non-Goals:**
- Full project management (no epics, sprints, dependencies between tasks)
- Third-party integrations (Slack, Jira, Google Calendar) in v1
- Real-time collaboration or multi-user conflict resolution
- Mobile native app (web responsive is sufficient)
- OAuth / SSO authentication (simple auth is acceptable for v1)

## Decisions

### Decision 1: Python (FastAPI) backend + React frontend

**Chosen**: FastAPI (Python) for the backend, React + Vite for the frontend.

**Why**: FastAPI is lightweight, async-friendly, and has first-class support for the Anthropic Python SDK. React gives a responsive, component-driven UI with minimal boilerplate via Vite. The combination lets a small team move fast without heavyweight frameworks.

**Alternatives considered**:
- Full-stack Next.js: Good but couples frontend/backend too tightly for this use case; harder to swap AI layer independently.
- Django: More batteries-included but heavier than needed; ORM adds ceremony for a simple data model.
- Flask: Simpler than FastAPI but lacks async support needed for non-blocking AI calls.

### Decision 2: SQLite for persistence (upgradeable to PostgreSQL)

**Chosen**: SQLite with SQLAlchemy ORM, file-based by default.

**Why**: Zero-config setup — perfect for lightweight/local deployments. SQLAlchemy abstracts the database layer so switching to PostgreSQL for production requires only a connection string change, not code changes.

**Alternatives considered**:
- PostgreSQL from day one: Over-engineered for a local/small-team tool; adds Docker dependency.
- JSON file store: No query capability, no transactions, breaks under concurrent writes.

### Decision 3: Claude API for AI extraction (structured output)

**Chosen**: Anthropic Claude API using tool use / structured JSON output to extract action items from freeform notes.

**Why**: Claude produces reliable structured output via tool use. The prompt can be tuned to return a list of `{description, owner, due_date}` objects. Using tool use ensures the response is parseable without brittle regex.

**Alternatives considered**:
- OpenAI GPT: Viable but Claude's tool use API gives cleaner structured extraction and aligns with the project stack.
- Local LLM (Ollama): No API cost, but quality of extraction from local models is lower; adds GPU/RAM dependency.
- Regex/NLP heuristics: Fast but brittle — fails on varied note formats.

### Decision 4: APScheduler for reminder scheduling (in-process)

**Chosen**: APScheduler running inside the FastAPI process for periodic reminder checks.

**Why**: No external queue or worker process needed. A daily or hourly job scans for due/overdue items and sends reminders via SMTP. Simple to deploy alongside the API.

**Alternatives considered**:
- Celery + Redis: Correct at scale, but massively over-engineered for a lightweight single-server app.
- Cron + script: Works but requires OS-level setup; harder to bundle with the app.

### Decision 5: Email via SMTP for reminders (configurable)

**Chosen**: SMTP (configurable via env vars) as the reminder transport in v1.

**Why**: Works with any email provider (Gmail, SendGrid, Mailgun) via standard config. No vendor lock-in.

**Alternatives considered**:
- In-app notifications only: Easy to build but users miss reminders when not logged in.
- Push notifications: Requires service workers + browser permissions; too complex for v1.

## Risks / Trade-offs

- **AI extraction accuracy** → Claude may misidentify owners or dates in ambiguous notes. Mitigation: Allow users to edit extracted items before saving; show confidence indicators or highlight fields AI was uncertain about.
- **SMTP deliverability** → Emails may land in spam. Mitigation: Document SPF/DKIM setup; allow users to verify reminder delivery in settings.
- **SQLite concurrency** → SQLite has write contention under concurrent users. Mitigation: Acceptable for small teams (< 20 users); document PostgreSQL upgrade path clearly.
- **APScheduler reliability** → Jobs are lost if the process restarts. Mitigation: Reschedule missed reminders on startup by scanning for due items; acceptable for daily cadence.
- **Prompt injection via meeting notes** → Malicious content in notes could attempt to manipulate the AI. Mitigation: System prompt instructs Claude to treat note content as data only; output is validated against a strict schema via tool use.
