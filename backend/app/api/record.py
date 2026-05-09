from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.record import DetectRecord
from app.schemas.record import DetectRecordResponse, DetectRecordListResponse

router = APIRouter(prefix="/api/records", tags=["识别记录模块"])


@router.get("", response_model=DetectRecordListResponse)
def get_records(
    page: int = 1,
    page_size: int = 10,
    disease_name: str = None,
    start_date: str = None,
    end_date: str = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(DetectRecord).filter(DetectRecord.user_id == current_user.id)
    
    if disease_name:
        query = query.filter(DetectRecord.disease_name.contains(disease_name))
    
    if start_date:
        query = query.filter(DetectRecord.create_time >= start_date)
    if end_date:
        query = query.filter(DetectRecord.create_time <= end_date)
    
    total = query.count()
    records = query.order_by(desc(DetectRecord.create_time)).offset((page - 1) * page_size).limit(page_size).all()
    
    return DetectRecordListResponse(
        total=total,
        items=[DetectRecordResponse.model_validate(r) for r in records]
    )


@router.get("/{record_id}", response_model=DetectRecordResponse)
def get_record_detail(
    record_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(DetectRecord).filter(DetectRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    
    if record.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="无权限访问此记录")
    
    return record


@router.delete("/{record_id}")
def delete_record(
    record_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(DetectRecord).filter(DetectRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    
    if record.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="无权限删除此记录")
    
    db.delete(record)
    db.commit()
    return {"message": "删除成功"}
