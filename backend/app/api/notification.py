from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.notification import Notification

router = APIRouter(prefix="/api/notifications", tags=["消息通知"])


class NotificationResponse(BaseModel):
    id: int
    user_id: int
    title: str
    content: Optional[str]
    notify_type: str
    is_read: int
    create_time: datetime

    class Config:
        from_attributes = True


@router.get("/list")
def list_notifications(
    page: int = 1,
    page_size: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Notification).filter(Notification.user_id == current_user.id)
    total = query.count()
    unread = db.query(Notification).filter(
        Notification.user_id == current_user.id, Notification.is_read == 0
    ).count()
    items = query.order_by(Notification.create_time.desc()).offset((page - 1) * page_size).limit(page_size).all()
    return {"total": total, "unread": unread, "items": [NotificationResponse.model_validate(i) for i in items]}


@router.post("/mark-all-read")
def mark_all_read(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    db.query(Notification).filter(
        Notification.user_id == current_user.id, Notification.is_read == 0
    ).update({"is_read": 1})
    db.commit()
    return {"message": "全部已读"}


@router.delete("/{notify_id}")
def delete_notification(
    notify_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    notify = db.query(Notification).filter(
        Notification.id == notify_id, Notification.user_id == current_user.id
    ).first()
    if notify:
        db.delete(notify)
        db.commit()
    return {"message": "删除成功"}
