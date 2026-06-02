# Action Item Dashboard

## Purpose

Provides users with a unified dashboard view to browse, filter, search, and manage all action items across all meetings.

## Requirements

### Requirement: Dashboard displays all action items
The system SHALL provide a dashboard view that lists all action items across all meetings, showing description, owner, due date, and status for each item.

#### Scenario: Dashboard shows all items
- **WHEN** a user navigates to the dashboard
- **THEN** the system SHALL display all action items sorted by due date ascending (undated items last)

#### Scenario: Empty state displayed when no items exist
- **WHEN** there are no action items in the system
- **THEN** the system SHALL display an empty state message prompting the user to import meeting notes

### Requirement: Dashboard supports filtering by status
The system SHALL allow users to filter the action item list to show only items matching a selected status (Open, In Progress, Done, or All).

#### Scenario: Filter by Open
- **WHEN** a user selects the "Open" filter
- **THEN** the system SHALL display only action items with status Open

#### Scenario: Filter by Done
- **WHEN** a user selects the "Done" filter
- **THEN** the system SHALL display only action items with status Done

#### Scenario: Filter cleared shows all
- **WHEN** a user selects "All" or clears the filter
- **THEN** the system SHALL display all action items regardless of status

### Requirement: Dashboard supports filtering by owner
The system SHALL allow users to filter action items by owner name, showing only items assigned to the selected owner.

#### Scenario: Filter by owner name
- **WHEN** a user selects or types an owner name in the owner filter
- **THEN** the system SHALL display only action items whose owner matches that name

### Requirement: Dashboard supports search by keyword
The system SHALL allow users to search action items by keyword, matching against the item description.

#### Scenario: Keyword matches description
- **WHEN** a user enters a keyword in the search box
- **THEN** the system SHALL display only action items whose description contains the keyword (case-insensitive)

#### Scenario: No search results
- **WHEN** the search keyword matches no action item descriptions
- **THEN** the system SHALL display a "no results" message

### Requirement: Overdue items are visually highlighted
The system SHALL visually distinguish overdue action items (Open or In Progress items past their due date) from items that are on track.

#### Scenario: Overdue item highlighted
- **WHEN** an Open or In Progress item has a due_date in the past
- **THEN** the system SHALL render that item with a visual indicator (e.g., red badge or warning icon)

#### Scenario: Done items not highlighted as overdue
- **WHEN** a Done item has a due_date in the past
- **THEN** the system SHALL NOT apply the overdue indicator

### Requirement: Status can be updated directly from the dashboard
The system SHALL allow users to change an action item's status directly from the dashboard without navigating to a detail view.

#### Scenario: Inline status update
- **WHEN** a user changes the status dropdown for an item on the dashboard
- **THEN** the system SHALL update the item's status immediately and reflect the change in the list
