from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.core.database import Base


class Disease(Base):
    __tablename__ = "diseases"

    id = Column(Integer, primary_key=True, index=True)
    crop_name = Column(String(50), nullable=False, index=True)
    disease_name = Column(String(100), nullable=False, index=True)
    disease_type = Column(String(50), nullable=True)
    symptom = Column(Text, nullable=True)
    cause = Column(Text, nullable=True)
    prevention = Column(Text, nullable=True)
    image_url = Column(String(255), nullable=True)
    create_time = Column(DateTime, server_default=func.now())
