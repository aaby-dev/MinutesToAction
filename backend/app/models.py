import enum
from datetime import datetime, date
from sqlalchemy import String, Text, Date, DateTime, Enum, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class ActionStatus(str, enum.Enum):
    open = "Open"
    in_progress = "In Progress"
    done = "Done"


class Meeting(Base):
    __tablename__ = "meetings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    date: Mapped[date] = mapped_column(Date, nullable=False)
    notes: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    action_items: Mapped[list["ActionItem"]] = relationship("ActionItem", back_populates="meeting")


class ActionItem(Base):
    __tablename__ = "action_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    meeting_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("meetings.id"), nullable=True)
    description: Mapped[str] = mapped_column(String(2000), nullable=False)
    owner: Mapped[str | None] = mapped_column(String(255), nullable=True)
    due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    status: Mapped[ActionStatus] = mapped_column(
        Enum(ActionStatus), default=ActionStatus.open, nullable=False
    )
    completed_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    meeting: Mapped["Meeting | None"] = relationship("Meeting", back_populates="action_items")
    reminder_logs: Mapped[list["ReminderLog"]] = relationship("ReminderLog", back_populates="action_item")


class ReminderLog(Base):
    __tablename__ = "reminder_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    action_item_id: Mapped[int] = mapped_column(Integer, ForeignKey("action_items.id"), nullable=False)
    recipient: Mapped[str] = mapped_column(String(255), nullable=False)
    sent_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    action_item: Mapped["ActionItem"] = relationship("ActionItem", back_populates="reminder_logs")
