import logging
import smtplib
from datetime import date, datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from sqlalchemy.orm import Session
from app.config import settings
from app.database import SessionLocal
from app.models import ActionItem, ActionStatus, ReminderLog

logger = logging.getLogger(__name__)


def _send_email(to_address: str, subject: str, body: str) -> None:
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = settings.smtp_from
    msg["To"] = to_address
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
        if settings.smtp_use_tls:
            server.starttls()
        if settings.smtp_user:
            server.login(settings.smtp_user, settings.smtp_password)
        server.sendmail(settings.smtp_from, to_address, msg.as_string())


def _already_reminded_today(db: Session, item_id: int, recipient: str) -> bool:
    today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    return (
        db.query(ReminderLog)
        .filter(
            ReminderLog.action_item_id == item_id,
            ReminderLog.recipient == recipient,
            ReminderLog.sent_at >= today_start,
        )
        .first()
        is not None
    )


def run_reminder_job() -> None:
    db: Session = SessionLocal()
    try:
        today = date.today()
        candidates = (
            db.query(ActionItem)
            .filter(
                ActionItem.status.in_([ActionStatus.open, ActionStatus.in_progress]),
                ActionItem.due_date <= today,
                ActionItem.due_date.isnot(None),
                ActionItem.owner.isnot(None),
            )
            .all()
        )

        for item in candidates:
            recipient = item.owner
            if not recipient or "@" not in recipient:
                continue

            if _already_reminded_today(db, item.id, recipient):
                continue

            subject = f"Action item reminder: {item.description[:60]}"
            body = (
                f"Hi {item.owner},\n\n"
                f"This is a reminder for the following action item:\n\n"
                f"  {item.description}\n\n"
                f"  Due date: {item.due_date}\n"
                f"  Status:   {item.status.value}\n\n"
                f"View it here: {settings.app_base_url}\n\n"
                f"Minutes to Action"
            )

            try:
                _send_email(recipient, subject, body)
                log = ReminderLog(action_item_id=item.id, recipient=recipient)
                db.add(log)
                db.commit()
                logger.info("Reminder sent to %s for action item %d", recipient, item.id)
            except Exception:
                logger.exception(
                    "Failed to send reminder to %s for action item %d — will retry next run",
                    recipient,
                    item.id,
                )
    finally:
        db.close()
