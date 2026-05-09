from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.core.database import get_db
from app.core.security import get_current_user, get_current_admin
from app.models.user import User
from app.models.feedback import Feedback
from app.models.record import DetectRecord
from app.schemas.feedback import FeedbackCreate, FeedbackUpdate, FeedbackResponse, FeedbackListResponse

router = APIRouter(prefix="/api/feedbacks", tags=["反馈模块"])


@router.post("", response_model=FeedbackResponse)
def create_feedback(
    feedback_data: FeedbackCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(DetectRecord).filter(DetectRecord.id == feedback_data.record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="识别记录不存在")
    
    existing_feedback = db.query(Feedback).filter(
        Feedback.record_id == feedback_data.record_id,
        Feedback.user_id == current_user.id
    ).first()
    if existing_feedback:
        raise HTTPException(status_code=400, detail="该记录已提交过反馈")
    
    feedback = Feedback(
        record_id=feedback_data.record_id,
        user_id=current_user.id,
        predicted_result=feedback_data.predicted_result,
        correct_result=feedback_data.correct_result,
        feedback_content=feedback_data.feedback_content,
        status="pending"
    )
    db.add(feedback)
    db.commit()
    db.refresh(feedback)
    return feedback


@router.get("", response_model=FeedbackListResponse)
def get_feedbacks(
    page: int = 1,
    page_size: int = 10,
    status: str = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role == "admin":
        query = db.query(Feedback)
    else:
        query = db.query(Feedback).filter(Feedback.user_id == current_user.id)
    
    if status:
        query = query.filter(Feedback.status == status)
    
    total = query.count()
    feedbacks = query.order_by(desc(Feedback.create_time)).offset((page - 1) * page_size).limit(page_size).all()
    
    return FeedbackListResponse(
        total=total,
        items=[FeedbackResponse.model_validate(f) for f in feedbacks]
    )


@router.put("/{feedback_id}", response_model=FeedbackResponse)
def update_feedback_status(
    feedback_id: int,
    update_data: FeedbackUpdate,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not feedback:
        raise HTTPException(status_code=404, detail="反馈不存在")
    
    feedback.status = update_data.status
    db.commit()
    db.refresh(feedback)
    return feedback


@router.delete("/{feedback_id}")
def delete_feedback(
    feedback_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not feedback:
        raise HTTPException(status_code=404, detail="反馈不存在")
    
    if feedback.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="无权限删除此反馈")
    
    db.delete(feedback)
    db.commit()
    return {"message": "删除成功"}
