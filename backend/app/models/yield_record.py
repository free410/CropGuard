from sqlalchemy import Column, Integer, String, DECIMAL, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base


class YieldRecord(Base):
    """产量记录"""
    __tablename__ = "yield_records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    crop_name = Column(String(50), nullable=False)
    field_name = Column(String(100), nullable=True)
    area = Column(DECIMAL(10, 2), nullable=True)  # 面积（亩）
    planted_area = Column(DECIMAL(10, 2), nullable=True)  # 种植面积
    expected_yield = Column(DECIMAL(10, 2), nullable=True)  # 预期产量（kg）
    actual_yield = Column(DECIMAL(10, 2), nullable=True)  # 实际产量（kg）
    yield_unit = Column(String(20), default="kg")  # 产量单位
    record_date = Column(DateTime, server_default=func.now())
    create_time = Column(DateTime, server_default=func.now())
