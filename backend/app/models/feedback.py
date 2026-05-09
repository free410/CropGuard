from sqlalchemy import Column, Integer, String, Text, Enum, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base


class Feedback(Base):
    __tablename__ = "feedbacks"

    id = Column(Integer, primary_key=True, index=True)
    record_id = Column(Integer, ForeignKey("detect_records.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    predicted_result = Column(String(100), nullable=False)
    correct_result = Column(String(100), nullable=False)
    feedback_content = Column(Text, nullable=True)
    status = Column(Enum("pending", "approved", "rejected", name="feedback_status"), default="pending")
    create_time = Column(DateTime, server_default=func.now())
