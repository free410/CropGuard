from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class FeedbackCreate(BaseModel):
    record_id: int
    predicted_result: str
    correct_result: str
    feedback_content: Optional[str] = None


class FeedbackUpdate(BaseModel):
    status: str


class FeedbackResponse(BaseModel):
    id: int
    record_id: int
    user_id: int
    predicted_result: str
    correct_result: str
    feedback_content: Optional[str] = None
    status: str
    create_time: datetime

    class Config:
        from_attributes = True


class FeedbackListResponse(BaseModel):
    total: int
    items: list[FeedbackResponse]
