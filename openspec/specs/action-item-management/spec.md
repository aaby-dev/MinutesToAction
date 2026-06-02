# Action Item Management

## Purpose

Provides the core CRUD operations for action items, including manual creation, status transitions, editing, deletion, and linking to source meetings.

## Requirements

### Requirement: Action items can be created manually
The system SHALL allow users to create action items manually (without AI extraction), specifying description, owner, and due date.

#### Scenario: Manual creation with all fields
- **WHEN** a user submits a new action item with description, owner, and due date
- **THEN** the system SHALL persist the item with status "Open" and return its unique ID

#### Scenario: Manual creation without optional fields
- **WHEN** a user submits a new action item with only a description (owner and due date omitted)
- **THEN** the system SHALL persist the item with status "Open", owner null, and due_date null

#### Scenario: Empty description rejected
- **WHEN** a user attempts to create an action item with a blank description
- **THEN** the system SHALL return a validation error and SHALL NOT persist the item

### Requirement: Action item status can be updated
The system SHALL allow users to transition an action item's status through the states Open, In Progress, and Done.

#### Scenario: Transition Open to In Progress
- **WHEN** a user sets an Open action item to "In Progress"
- **THEN** the system SHALL update and persist the new status

#### Scenario: Transition In Progress to Done
- **WHEN** a user sets an In Progress action item to "Done"
- **THEN** the system SHALL update and persist the new status and SHALL record a completed_at timestamp

#### Scenario: Invalid status value rejected
- **WHEN** a user submits a status value not in {Open, In Progress, Done}
- **THEN** the system SHALL return a validation error

### Requirement: Action items can be edited
The system SHALL allow users to update the description, owner, or due date of any action item that is not Done.

#### Scenario: Edit owner on open item
- **WHEN** a user updates the owner field of an Open or In Progress action item
- **THEN** the system SHALL persist the new owner value

#### Scenario: Done items cannot be edited
- **WHEN** a user attempts to edit a Done action item
- **THEN** the system SHALL return an error indicating the item is closed

### Requirement: Action items can be deleted
The system SHALL allow users to permanently delete an action item regardless of its status.

#### Scenario: Delete action item
- **WHEN** a user confirms deletion of an action item
- **THEN** the system SHALL remove the item and it SHALL NOT appear in any subsequent queries

### Requirement: Action items are linked to meetings
Each action item SHALL reference the meeting from which it originated (if created via AI extraction) or be marked as standalone (if created manually).

#### Scenario: Item linked to meeting
- **WHEN** an action item is created from an AI extraction of meeting notes
- **THEN** the item SHALL include a meeting_id reference to its source meeting

#### Scenario: Standalone item has no meeting link
- **WHEN** an action item is created manually without a meeting context
- **THEN** the item SHALL have meeting_id set to null
