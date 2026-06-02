# AI Extraction

## Purpose

Uses the Claude API to extract structured action items from raw meeting notes, presenting them to users for review before persistence.

## Requirements

### Requirement: AI extracts action items from meeting notes
The system SHALL send meeting notes to the Claude API and extract a list of action items, each containing a description, an owner name (if identifiable), and a due date (if identifiable).

#### Scenario: Notes contain clear action items
- **WHEN** meeting notes include statements like "John will prepare the report by Friday"
- **THEN** the system SHALL return at least one action item with description "Prepare the report", owner "John", and a resolved due date

#### Scenario: No action items found
- **WHEN** meeting notes contain no actionable statements
- **THEN** the system SHALL return an empty list of action items without error

#### Scenario: Owner not identifiable
- **WHEN** an action item exists but no owner is mentioned
- **THEN** the system SHALL return the action item with owner set to null

#### Scenario: Due date not identifiable
- **WHEN** an action item exists but no due date is mentioned
- **THEN** the system SHALL return the action item with due_date set to null

### Requirement: Extracted action items are presented for review before saving
The system SHALL display the AI-extracted action items to the user for review and editing before persisting them, so that inaccurate extractions can be corrected.

#### Scenario: User edits extracted item before saving
- **WHEN** the system displays extracted action items and the user modifies an owner or due date
- **THEN** the system SHALL save the user-modified values, not the original AI values

#### Scenario: User dismisses an extracted item
- **WHEN** the user removes one of the AI-suggested action items from the review list
- **THEN** the system SHALL NOT persist that item

### Requirement: AI extraction handles API errors gracefully
The system SHALL detect failures from the Claude API and surface a user-facing error without losing the submitted meeting notes.

#### Scenario: Claude API is unavailable
- **WHEN** the Claude API returns an error or times out during extraction
- **THEN** the system SHALL display an error message and SHALL retain the submitted notes so the user can retry
