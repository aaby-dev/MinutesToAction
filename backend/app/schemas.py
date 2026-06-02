import datetime as dt
from typing import Optional
from pydantic import BaseModel, Field
from app.models import ActionStatus


class MeetingCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    date: Optional[dt.date] = None
    notes: str = Field(..., min_length=1, max_length=50000)


class MeetingResponse(BaseModel):
    id: int
    title: str
    date: dt.date
    notes: str
    created_at: dt.datetime

    model_config = {"from_attributes": True}


class ExtractedActionItem(BaseModel):
    description: str
    owner: Optional[str] = None
    due_date: Optional[dt.date] = None


class ActionItemCreate(BaseModel):
    meeting_id: Optional[int] = None
    description: str = Field(..., min_length=1, max_length=2000)
    owner: Optional[str] = Field(None, max_length=255)
    due_date: Optional[dt.date] = None


class ActionItemUpdate(BaseModel):
    description: Optional[str] = Field(None, min_length=1, max_length=2000)
    owner: Optional[str] = Field(None, max_length=255)
    due_date: Optional[dt.date] = None
    status: Optional[ActionStatus] = None


class ActionItemResponse(BaseModel):
    id: int
    meeting_id: Optional[int] = None
    description: str
    owner: Optional[str] = None
    due_date: Optional[dt.date] = None
    status: ActionStatus
    completed_at: Optional[dt.datetime] = None
    created_at: dt.datetime

    model_config = {"from_attributes": True}
