from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class DetectRecordBase(BaseModel):
    crop_name: str
    disease_name: str
    confidence: float = Field(..., ge=0, le=100)
    severity: str = Field(default="轻度")
    suggestion: Optional[str] = None


class DetectRecordResponse(DetectRecordBase):
    id: int
    user_id: int
    image_url: str
    create_time: datetime

    class Config:
        from_attributes = True


class DetectRecordListResponse(BaseModel):
    total: int
    items: list[DetectRecordResponse]


class DetectResult(BaseModel):
    crop_name: str
    disease_name: str
    confidence: float
    severity: str
    suggestion: str
