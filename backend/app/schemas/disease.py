from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class DiseaseBase(BaseModel):
    crop_name: str = Field(..., min_length=1, max_length=50)
    disease_name: str = Field(..., min_length=1, max_length=100)
    disease_type: Optional[str] = None
    symptom: Optional[str] = None
    cause: Optional[str] = None
    prevention: Optional[str] = None
    image_url: Optional[str] = None


class DiseaseCreate(DiseaseBase):
    pass


class DiseaseUpdate(BaseModel):
    crop_name: Optional[str] = None
    disease_name: Optional[str] = None
    disease_type: Optional[str] = None
    symptom: Optional[str] = None
    cause: Optional[str] = None
    prevention: Optional[str] = None
    image_url: Optional[str] = None


class DiseaseResponse(DiseaseBase):
    id: int
    create_time: datetime

    class Config:
        from_attributes = True


class DiseaseListResponse(BaseModel):
    total: int
    items: list[DiseaseResponse]
