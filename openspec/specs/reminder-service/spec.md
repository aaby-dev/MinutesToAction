# Reminder Service

## Purpose

Periodically checks for due and overdue action items and delivers email reminders to their owners, with configurable frequency and duplicate-prevention history tracking.

## Requirements

### Requirement: Reminders are sent for due and overdue action items
The system SHALL periodically check for action items that are Open or In Progress and have a due_date that is today or in the past, and SHALL send a reminder to the item's owner.

#### Scenario: Reminder sent for item due today
- **WHEN** the reminder job runs and an Open item has a due_date equal to today
- **THEN** the system SHALL send a reminder notification to the item's owner

#### Scenario: Reminder sent for overdue item
- **WHEN** the reminder job runs and an Open or In Progress item has a due_date in the past
- **THEN** the system SHALL send a reminder notification to the item's owner

#### Scenario: Done items do not trigger reminders
- **WHEN** the reminder job runs and an item's status is Done
- **THEN** the system SHALL NOT send a reminder for that item

#### Scenario: Items without owners do not trigger reminders
- **WHEN** the reminder job runs and an item has no owner set
- **THEN** the system SHALL NOT send a reminder for that item

#### Scenario: Items without due dates do not trigger reminders
- **WHEN** the reminder job runs and an item has no due_date set
- **THEN** the system SHALL NOT send a reminder for that item

### Requirement: Reminders are delivered via email
The system SHALL send reminders as emails to the owner's email address via a configurable SMTP server.

#### Scenario: Reminder email sent successfully
- **WHEN** a reminder is triggered for an item with a resolvable owner email
- **THEN** the system SHALL send an email containing the action item description, due date, and a link to the item

#### Scenario: SMTP failure is logged and retried
- **WHEN** the SMTP server is unavailable during a reminder attempt
- **THEN** the system SHALL log the failure and SHALL retry on the next scheduled run

### Requirement: Reminder frequency is configurable
The system SHALL allow administrators to configure how often the reminder job runs (e.g., daily, hourly) via an environment variable or settings file.

#### Scenario: Default reminder frequency
- **WHEN** no frequency is configured
- **THEN** the system SHALL default to running the reminder job once per day

#### Scenario: Custom frequency applied
- **WHEN** a valid cron expression or interval is configured
- **THEN** the system SHALL run the reminder job at that frequency

### Requirement: Reminder history is recorded
The system SHALL record each reminder sent, including the action item ID, recipient, and timestamp, to avoid duplicate reminders within the same day.

#### Scenario: No duplicate reminders in same day
- **WHEN** a reminder has already been sent for an item today
- **THEN** the system SHALL NOT send a second reminder for that item on the same day
