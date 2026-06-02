from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import ActionItem, ActionStatus
from app.schemas import ActionItemCreate, ActionItemUpdate, ActionItemResponse

router = APIRouter(prefix="/api/action-items", tags=["action-items"])


@router.post("", response_model=ActionItemResponse, status_code=201)
def create_action_item(payload: ActionItemCreate, db: Session = Depends(get_db)):
    item = ActionItem(
        meeting_id=payload.meeting_id,
        description=payload.description,
        owner=payload.owner,
        due_date=payload.due_date,
        status=ActionStatus.open,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("", response_model=list[ActionItemResponse])
def list_action_items(
    status: Optional[ActionStatus] = Query(None),
    owner: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(ActionItem)
    if status:
        query = query.filter(ActionItem.status == status)
    if owner:
        query = query.filter(func.lower(ActionItem.owner) == func.lower(owner))
    if search:
        query = query.filter(ActionItem.description.ilike(f"%{search}%"))
    items = query.order_by(
        ActionItem.due_date.is_(None),
        ActionItem.due_date.asc(),
    ).all()
    return items


@router.patch("/{item_id}", response_model=ActionItemResponse)
def update_action_item(item_id: int, payload: ActionItemUpdate, db: Session = Depends(get_db)):
    item = db.get(ActionItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Action item not found")

    is_status_only = (
        payload.status is not None
        and payload.description is None
        and payload.owner is None
        and payload.due_date is None
    )
    if item.status == ActionStatus.done and not is_status_only:
        raise HTTPException(status_code=409, detail="Cannot edit a completed action item")

    if payload.description is not None:
        item.description = payload.description
    if payload.owner is not None:
        item.owner = payload.owner
    if payload.due_date is not None:
        item.due_date = payload.due_date
    if payload.status is not None:
        if payload.status == ActionStatus.done and item.status != ActionStatus.done:
            item.completed_at = datetime.utcnow()
        item.status = payload.status

    db.commit()
    db.refresh(item)
    return item


@router.delete("/{item_id}", status_code=204)
def delete_action_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(ActionItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Action item not found")
    db.delete(item)
    db.commit()
