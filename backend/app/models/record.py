from sqlalchemy import Column, Integer, String, Text, Enum, DateTime, ForeignKey, DECIMAL
from sqlalchemy.sql import func
from app.core.database import Base


class DetectRecord(Base):
    __tablename__ = "detect_records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    image_url = Column(String(255), nullable=False)
    crop_name = Column(String(50), nullable=False)
    disease_name = Column(String(100), nullable=False)
    confidence = Column(DECIMAL(5, 2), nullable=False)
    severity = Column(Enum("轻度", "中度", "重度", name="severity_level"), default="轻度")
    suggestion = Column(Text, nullable=True)
    create_time = Column(DateTime, server_default=func.now())
