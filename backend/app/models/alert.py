from sqlalchemy import Column, Integer, String, Text, Enum, DateTime, ForeignKey, DECIMAL
from sqlalchemy.sql import func
from app.core.database import Base


class Alert(Base):
    """病虫害预警"""
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    crop_name = Column(String(50), nullable=False)
    disease_name = Column(String(100), nullable=False)
    risk_level = Column(Enum("高风险", "中风险", "低风险", name="risk_level"), default="低风险")
    description = Column(Text, nullable=True)
    is_read = Column(Integer, default=0)  # 0=未读, 1=已读
    create_time = Column(DateTime, server_default=func.now())
