from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base


class OperationLog(Base):
    """操作日志"""
    __tablename__ = "operation_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    action = Column(String(100), nullable=False)  # 操作类型
    target_type = Column(String(50), nullable=True)  # 目标类型 (user/disease/record/...)
    target_id = Column(Integer, nullable=True)  # 目标ID
    description = Column(Text, nullable=True)
    ip_address = Column(String(50), nullable=True)
    create_time = Column(DateTime, server_default=func.now())
