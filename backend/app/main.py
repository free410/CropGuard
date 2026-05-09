from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from app.core.config import settings
from app.core.database import Base, engine
from app.api import (
    auth_router, user_router, detect_router,
    record_router, disease_router, statistics_router, feedback_router,
    alert_router, pesticide_router, yield_router,
    calendar_router, field_router, notification_router,
    favorite_router, log_router
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI农作物病虫害识别系统",
    description="基于人工智能的农作物病虫害识别与管理平台",
    version="1.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(detect_router)
app.include_router(record_router)
app.include_router(disease_router)
app.include_router(statistics_router)
app.include_router(feedback_router)
app.include_router(alert_router)
app.include_router(pesticide_router)
app.include_router(yield_router)
app.include_router(calendar_router)
app.include_router(field_router)
app.include_router(notification_router)
app.include_router(favorite_router)
app.include_router(log_router)


@app.get("/")
def root():
    return {"message": "AI农作物病虫害识别系统 API", "version": "1.1.0"}


@app.get("/api/health")
def health_check():
    return {"status": "ok"}
