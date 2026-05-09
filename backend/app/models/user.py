from sqlalchemy import Column, Integer, String, Enum, DateTime
from sqlalchemy.sql import func
from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=True)
    role = Column(Enum("user", "admin", name="user_role"), default="user")
    status = Column(Enum("active", "inactive", "banned", name="user_status"), default="active")
    create_time = Column(DateTime, server_default=func.now())
