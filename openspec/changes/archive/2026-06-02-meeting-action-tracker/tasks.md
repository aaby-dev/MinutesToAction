## 1. Project Setup

- [x] 1.1 Initialise Python project with FastAPI, SQLAlchemy, Alembic, and Anthropic SDK dependencies (pyproject.toml / requirements.txt)
- [x] 1.2 Initialise React + Vite frontend project in a `frontend/` directory
- [x] 1.3 Configure environment variable loading (python-dotenv) for ANTHROPIC_API_KEY, SMTP settings, and DATABASE_URL
- [x] 1.4 Create SQLite database setup with SQLAlchemy engine and session factory
- [x] 1.5 Set up Alembic for database migrations

## 2. Database Models & Migrations

- [x] 2.1 Create `Meeting` model (id, title, date, notes, created_at)
- [x] 2.2 Create `ActionItem` model (id, meeting_id nullable, description, owner nullable, due_date nullable, status, completed_at nullable, created_at)
- [x] 2.3 Create `ReminderLog` model (id, action_item_id, recipient, sent_at)
- [x] 2.4 Generate and apply initial Alembic migration

## 3. Note Ingestion API

- [x] 3.1 Implement `POST /api/meetings` endpoint — validate title + notes, persist meeting record, return meeting ID
- [x] 3.2 Implement `GET /api/meetings/{id}` endpoint — return full meeting record or 404
- [x] 3.3 Write unit tests for note ingestion validation (empty title, empty notes)

## 4. AI Extraction

- [x] 4.1 Implement Claude API extraction service using tool use to return structured `[{description, owner, due_date}]` list
- [x] 4.2 Implement `POST /api/meetings/{id}/extract` endpoint — call extraction service and return raw extracted items (not yet persisted)
- [x] 4.3 Handle Claude API errors gracefully — return 502 with error message, preserve meeting record
- [x] 4.4 Write unit tests for extraction service (happy path, empty result, API error)

## 5. Action Item Management API

- [x] 5.1 Implement `POST /api/action-items` endpoint — create item (manual or from extraction), default status to Open
- [x] 5.2 Implement `PATCH /api/action-items/{id}` endpoint — update description, owner, due_date, or status; validate status enum; set completed_at when transitioning to Done; reject edits on Done items
- [x] 5.3 Implement `DELETE /api/action-items/{id}` endpoint
- [x] 5.4 Implement `GET /api/action-items` endpoint — support query params: status, owner, search (keyword on description)
- [x] 5.5 Write unit tests for status transitions, validation errors, and Done-item edit rejection

## 6. Reminder Service

- [x] 6.1 Implement SMTP email sender utility using configurable SMTP env vars
- [x] 6.2 Implement reminder job: query Open/In Progress items with due_date ≤ today, skip items with no owner or no due_date, skip items already reminded today (check ReminderLog)
- [x] 6.3 Persist each sent reminder to ReminderLog
- [x] 6.4 Integrate APScheduler into FastAPI lifespan to run reminder job on configurable interval (default: daily)
- [x] 6.5 Write unit tests for reminder job logic (due today, overdue, done skipped, no-owner skipped, duplicate skipped)

## 7. Frontend — Note Ingestion & Extraction Review

- [x] 7.1 Build `MeetingForm` component — title, date picker (defaults to today), notes textarea, submit button
- [x] 7.2 On submit: call `POST /api/meetings` then `POST /api/meetings/{id}/extract`; display loading state during AI extraction
- [x] 7.3 Build `ExtractionReview` component — editable list of extracted action items; allow editing description/owner/due_date per item; allow removing items; confirm button to save selected items via `POST /api/action-items`
- [x] 7.4 Handle extraction API error — show error banner with retry option; keep meeting notes form pre-filled

## 8. Frontend — Dashboard

- [x] 8.1 Build `Dashboard` page — fetch and display all action items sorted by due_date ascending (undated last)
- [x] 8.2 Add status filter tabs (All / Open / In Progress / Done)
- [x] 8.3 Add owner filter dropdown populated from distinct owners in the data
- [x] 8.4 Add keyword search input filtering by description
- [x] 8.5 Apply overdue visual indicator (red badge) to Open/In Progress items past due date
- [x] 8.6 Add inline status dropdown per row — call `PATCH /api/action-items/{id}` on change and update UI

## 9. Frontend — Manual Action Item Creation

- [x] 9.1 Add "New Action Item" button on dashboard opening a modal form (description required, owner and due date optional)
- [x] 9.2 On submit call `POST /api/action-items` and refresh dashboard list

## 10. Integration & Wiring

- [x] 10.1 Configure FastAPI CORS to allow the Vite dev server origin
- [x] 10.2 Add static file serving of built React app from FastAPI for production mode
- [x] 10.3 Write a `Makefile` or `run.sh` with `dev` target (starts both backend and frontend) and `prod` target

## 11. End-to-End Testing & Hardening

- [x] 11.1 Manual end-to-end test: submit meeting notes → review extracted items → confirm → verify on dashboard
- [x] 11.2 Manual test: edit item status on dashboard, confirm Done item shows completed_at
- [x] 11.3 Manual test: trigger reminder job with a due-today item, verify email received and ReminderLog entry created
- [x] 11.4 Add input length limits to notes and description fields (backend validation)
- [x] 11.5 Verify prompt injection mitigation: notes containing instruction-like text produce only structured action items
