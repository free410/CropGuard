from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base


class FarmCalendar(Base):
    """农事日历"""
    __tablename__ = "farm_calendar"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=True)
    crop_name = Column(String(50), nullable=True)
    event_type = Column(String(50), nullable=True)  # 播种/施肥/灌溉/防治/收获
    event_date = Column(DateTime, nullable=False)
    is_done = Column(Integer, default=0)  # 0=未完成, 1=已完成
    is_public = Column(Integer, default=1)  # 1=公开, 0=私有
    create_time = Column(DateTime, server_default=func.now())
