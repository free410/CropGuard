from sqlalchemy import Column, Integer, String, DECIMAL, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base


class Field(Base):
    """地块管理"""
    __tablename__ = "fields"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    field_name = Column(String(100), nullable=False)
    area = Column(DECIMAL(10, 2), nullable=True)  # 面积（亩）
    location = Column(String(200), nullable=True)  # 位置
    crop_name = Column(String(50), nullable=True)  # 当前作物
    soil_type = Column(String(50), nullable=True)  # 土壤类型
    description = Column(Text, nullable=True)
    create_time = Column(DateTime, server_default=func.now())
