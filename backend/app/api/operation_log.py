from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.operation_log import OperationLog

router = APIRouter(prefix="/api/logs", tags=["操作日志"])


class LogResponse(BaseModel):
    id: int
    user_id: int
    action: str
    target_type: Optional[str]
    target_id: Optional[int]
    description: Optional[str]
    ip_address: Optional[str]
    create_time: datetime

    class Config:
        from_attributes = True


@router.get("/list")
def list_logs(
    page: int = 1,
    page_size: int = 20,
    action: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(OperationLog).filter(OperationLog.user_id == current_user.id)
    if action:
        query = query.filter(OperationLog.action == action)
    total = query.count()
    items = query.order_by(OperationLog.create_time.desc()).offset((page - 1) * page_size).limit(page_size).all()
    return {"total": total, "items": [LogResponse.model_validate(i) for i in items]}


def log_action(db: Session, user_id: int, action: str, target_type: str = None,
                target_id: int = None, description: str = None, ip_address: str = None):
    """记录操作日志的辅助函数"""
    log = OperationLog(
        user_id=user_id, action=action, target_type=target_type,
        target_id=target_id, description=description, ip_address=ip_address
    )
    db.add(log)
    db.commit()
