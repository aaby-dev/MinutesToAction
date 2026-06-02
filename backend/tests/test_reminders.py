from datetime import date, datetime, timedelta
from unittest.mock import patch, MagicMock

import pytest
from app.models import ActionItem, ActionStatus, ReminderLog
from app.services.reminders import run_reminder_job


def _make_item(db, description, owner, due_date, status=ActionStatus.open):
    item = ActionItem(description=description, owner=owner, due_date=due_date, status=status)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def test_reminder_sent_for_item_due_today(db):
    _make_item(db, "Send report", "alice@example.com", date.today())
    with patch("app.services.reminders.SessionLocal", return_value=db), \
         patch("app.services.reminders._send_email") as mock_send:
        run_reminder_job()
    mock_send.assert_called_once()


def test_reminder_sent_for_overdue_item(db):
    _make_item(db, "Overdue task", "bob@example.com", date.today() - timedelta(days=2))
    with patch("app.services.reminders.SessionLocal", return_value=db), \
         patch("app.services.reminders._send_email") as mock_send:
        run_reminder_job()
    mock_send.assert_called_once()


def test_done_item_skipped(db):
    _make_item(db, "Finished task", "carol@example.com", date.today(), status=ActionStatus.done)
    with patch("app.services.reminders.SessionLocal", return_value=db), \
         patch("app.services.reminders._send_email") as mock_send:
        run_reminder_job()
    mock_send.assert_not_called()


def test_item_without_owner_skipped(db):
    _make_item(db, "No owner task", None, date.today())
    with patch("app.services.reminders.SessionLocal", return_value=db), \
         patch("app.services.reminders._send_email") as mock_send:
        run_reminder_job()
    mock_send.assert_not_called()


def test_item_without_due_date_skipped(db):
    item = ActionItem(description="No date task", owner="dave@example.com", due_date=None, status=ActionStatus.open)
    db.add(item)
    db.commit()
    with patch("app.services.reminders.SessionLocal", return_value=db), \
         patch("app.services.reminders._send_email") as mock_send:
        run_reminder_job()
    mock_send.assert_not_called()


def test_no_duplicate_reminder_same_day(db):
    item = _make_item(db, "Daily task", "eve@example.com", date.today())
    log = ReminderLog(action_item_id=item.id, recipient="eve@example.com", sent_at=datetime.utcnow())
    db.add(log)
    db.commit()
    with patch("app.services.reminders.SessionLocal", return_value=db), \
         patch("app.services.reminders._send_email") as mock_send:
        run_reminder_job()
    mock_send.assert_not_called()
