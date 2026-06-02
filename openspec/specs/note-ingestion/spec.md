# Note Ingestion

## Purpose

Allows users to submit freeform meeting notes and stores them as retrievable meeting records that serve as the source for AI extraction.

## Requirements

### Requirement: User can submit meeting notes
The system SHALL provide a form where users can paste or type freeform meeting notes, supply a meeting title, and optionally set a meeting date. Upon submission the notes SHALL be persisted as a meeting record.

#### Scenario: Successful note submission
- **WHEN** a user submits a non-empty meeting title and non-empty notes text
- **THEN** the system SHALL save the meeting record and return a unique meeting ID

#### Scenario: Empty notes rejected
- **WHEN** a user submits a form with blank notes or blank title
- **THEN** the system SHALL display a validation error and SHALL NOT save the record

#### Scenario: Meeting date defaults to today
- **WHEN** a user submits notes without specifying a meeting date
- **THEN** the system SHALL default the meeting date to the current date

### Requirement: Meeting records are retrievable
The system SHALL store each meeting with its title, date, raw notes text, and creation timestamp, and SHALL make each record retrievable by its unique ID.

#### Scenario: Retrieve existing meeting
- **WHEN** a valid meeting ID is requested
- **THEN** the system SHALL return the full meeting record including title, date, and notes

#### Scenario: Unknown meeting ID returns 404
- **WHEN** a meeting ID that does not exist is requested
- **THEN** the system SHALL return a not-found error
