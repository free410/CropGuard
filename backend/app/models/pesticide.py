from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base


class Pesticide(Base):
    """农药推荐"""
    __tablename__ = "pesticides"

    id = Column(Integer, primary_key=True, index=True)
    disease_name = Column(String(100), nullable=False, index=True)
    pesticide_name = Column(String(100), nullable=False)
    pesticide_type = Column(String(50), nullable=True)  # 杀菌剂/杀虫剂/除草剂
    usage = Column(Text, nullable=True)  # 用法用量
    precautions = Column(Text, nullable=True)  # 注意事项
    safety_interval = Column(String(50), nullable=True)  # 安全间隔期
    create_time = Column(DateTime, server_default=func.now())
