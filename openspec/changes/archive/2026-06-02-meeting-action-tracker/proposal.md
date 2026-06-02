## Why

Teams lose track of action items scattered across meeting notes, emails, and chat messages, leading to missed deadlines and accountability gaps. This lightweight app centralizes the entire cycle — from raw notes to tracked, reminded tasks — in one place.

## What Changes

- New web application that accepts freeform meeting notes as input
- AI-powered extraction of action items, owners, and due dates from meeting notes
- Action item management with status tracking (Open, In Progress, Done)
- Automated reminder system to notify owners of upcoming or overdue items
- Dashboard to view and filter all action items across meetings

## Capabilities

### New Capabilities

- `note-ingestion`: Accept meeting notes as freeform text input and store meeting records
- `ai-extraction`: Use AI (Claude API) to parse notes and extract structured action items with owner names, due dates, and descriptions
- `action-item-management`: CRUD operations for action items; status transitions (Open → In Progress → Done)
- `reminder-service`: Send email or in-app reminders to owners for open/in-progress items approaching or past their due date
- `action-item-dashboard`: View, filter, and search all action items across meetings by status, owner, or due date

### Modified Capabilities

<!-- No existing capabilities — this is a new application -->

## Impact

- New project: no existing code is modified
- External dependencies: Claude API (AI extraction), email service (reminders), lightweight database (SQLite or similar)
- All capabilities are net-new; no breaking changes to existing systems
