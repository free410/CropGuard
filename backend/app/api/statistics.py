from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from app.core.database import get_db
from app.core.security import get_current_user, get_current_admin
from app.models.user import User
from app.models.record import DetectRecord
from app.models.disease import Disease
from app.models.feedback import Feedback

router = APIRouter(prefix="/api/statistics", tags=["统计模块"])


@router.get("/dashboard")
def get_dashboard_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    today = datetime.now().date()
    today_start = datetime.combine(today, datetime.min.time())
    today_end = datetime.combine(today, datetime.max.time())

    total_detections = db.query(DetectRecord).filter(DetectRecord.user_id == current_user.id).count()

    today_detections = db.query(DetectRecord).filter(
        DetectRecord.user_id == current_user.id,
        DetectRecord.create_time >= today_start,
        DetectRecord.create_time <= today_end
    ).count()

    disease_count = db.query(Disease).count()

    high_risk_count = db.query(DetectRecord).filter(
        DetectRecord.user_id == current_user.id,
        DetectRecord.severity == "重度"
    ).count()

    week_start = today_start - timedelta(days=6)
    week_detections = db.query(DetectRecord).filter(
        DetectRecord.user_id == current_user.id,
        DetectRecord.create_time >= week_start,
        DetectRecord.create_time <= today_end
    ).count()

    yesterday_start = datetime.combine(today - timedelta(days=1), datetime.min.time())
    yesterday_end = datetime.combine(today - timedelta(days=1), datetime.max.time())
    yesterday_detections = db.query(DetectRecord).filter(
        DetectRecord.user_id == current_user.id,
        DetectRecord.create_time >= yesterday_start,
        DetectRecord.create_time <= yesterday_end
    ).count()

    week_growth = round((week_detections - yesterday_detections) / max(yesterday_detections, 1) * 100, 1)

    crop_stats = db.query(
        DetectRecord.crop_name,
        func.count(DetectRecord.id).label("count")
    ).filter(DetectRecord.user_id == current_user.id).group_by(DetectRecord.crop_name).all()

    severity_stats = db.query(
        DetectRecord.severity,
        func.count(DetectRecord.id).label("count")
    ).filter(DetectRecord.user_id == current_user.id).group_by(DetectRecord.severity).all()

    recent_records = db.query(DetectRecord).filter(
        DetectRecord.user_id == current_user.id
    ).order_by(desc(DetectRecord.create_time)).limit(10).all()

    disease_stats = db.query(
        DetectRecord.disease_name,
        func.count(DetectRecord.id).label("count")
    ).filter(DetectRecord.user_id == current_user.id).group_by(DetectRecord.disease_name).all()

    top_diseases = db.query(
        DetectRecord.disease_name,
        func.count(DetectRecord.id).label("count")
    ).filter(DetectRecord.user_id == current_user.id).group_by(
        DetectRecord.disease_name
    ).order_by(desc("count")).limit(8).all()

    monthly_stats = []
    for i in range(6):
        month_start = datetime.now().replace(day=1) - timedelta(days=30 * i)
        month_end = month_start + timedelta(days=30)
        count = db.query(DetectRecord).filter(
            DetectRecord.user_id == current_user.id,
            DetectRecord.create_time >= month_start,
            DetectRecord.create_time < month_end
        ).count()
        monthly_stats.insert(0, {
            "month": month_start.strftime("%Y-%m"),
            "count": count
        })

    crop_growth_map = {}
    for crop_name, count in crop_stats:
        crop_growth_map[crop_name] = count

    recent_records_with_image = db.query(DetectRecord).filter(
        DetectRecord.user_id == current_user.id,
        DetectRecord.image_url.isnot(None)
    ).order_by(desc(DetectRecord.create_time)).limit(6).all()

    return {
        "total_detections": total_detections,
        "today_detections": today_detections,
        "week_detections": week_detections,
        "yesterday_detections": yesterday_detections,
        "week_growth": week_growth,
        "disease_count": disease_count,
        "high_risk_count": high_risk_count,
        "crop_stats": [{"name": c[0], "value": c[1]} for c in crop_stats],
        "severity_stats": [{"name": s[0], "value": s[1]} for s in severity_stats],
        "recent_records": [
            {
                "id": r.id,
                "crop_name": r.crop_name,
                "disease_name": r.disease_name,
                "confidence": float(r.confidence),
                "severity": r.severity,
                "image_url": r.image_url or "",
                "create_time": r.create_time.isoformat()
            }
            for r in recent_records
        ],
        "disease_stats": [
            {"name": d[0], "value": d[1]}
            for d in disease_stats
        ],
        "trend_data": [
            {
                "date": (today - timedelta(days=6 - i)).strftime("%Y-%m-%d"),
                "count": db.query(DetectRecord).filter(
                    DetectRecord.user_id == current_user.id,
                    DetectRecord.create_time >= datetime.combine(today - timedelta(days=6 - i), datetime.min.time()),
                    DetectRecord.create_time <= datetime.combine(today - timedelta(days=6 - i), datetime.max.time())
                ).count()
            }
            for i in range(7)
        ],
        "monthly_stats": monthly_stats,
        "top_diseases": [{"name": d[0], "value": d[1]} for d in top_diseases],
        "gallery_images": [
            {
                "id": r.id,
                "image_url": r.image_url,
                "disease_name": r.disease_name,
                "crop_name": r.crop_name
            }
            for r in recent_records_with_image
        ]
    }


@router.get("/admin/overview")
def get_admin_overview(
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    total_users = db.query(User).count()
    active_users = db.query(User).filter(User.status == "active").count()
    total_records = db.query(DetectRecord).count()
    total_diseases = db.query(Disease).count()
    pending_feedbacks = db.query(Feedback).filter(Feedback.status == "pending").count()
    
    disease_by_crop = db.query(
        Disease.crop_name,
        func.count(Disease.id).label("count")
    ).group_by(Disease.crop_name).all()
    
    severity_stats = db.query(
        DetectRecord.severity,
        func.count(DetectRecord.id).label("count")
    ).group_by(DetectRecord.severity).all()
    
    return {
        "total_users": total_users,
        "active_users": active_users,
        "total_records": total_records,
        "total_diseases": total_diseases,
        "pending_feedbacks": pending_feedbacks,
        "disease_by_crop": [
            {"name": d[0], "value": d[1]}
            for d in disease_by_crop
        ],
        "severity_stats": [
            {"name": s[0], "value": s[1]}
            for s in severity_stats
        ]
    }


@router.get("/analysis")
def get_analysis_data(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    crop_stats = db.query(
        DetectRecord.crop_name,
        func.count(DetectRecord.id).label("count")
    ).filter(DetectRecord.user_id == current_user.id).group_by(DetectRecord.crop_name).all()
    
    severity_stats = db.query(
        DetectRecord.severity,
        func.count(DetectRecord.id).label("count")
    ).filter(DetectRecord.user_id == current_user.id).group_by(DetectRecord.severity).all()
    
    monthly_stats = []
    for i in range(6):
        month_start = datetime.now().replace(day=1) - timedelta(days=30 * i)
        month_end = month_start + timedelta(days=30)
        count = db.query(DetectRecord).filter(
            DetectRecord.user_id == current_user.id,
            DetectRecord.create_time >= month_start,
            DetectRecord.create_time < month_end
        ).count()
        monthly_stats.insert(0, {
            "month": month_start.strftime("%Y-%m"),
            "count": count
        })
    
    top_diseases = db.query(
        DetectRecord.disease_name,
        func.count(DetectRecord.id).label("count")
    ).filter(DetectRecord.user_id == current_user.id).group_by(
        DetectRecord.disease_name
    ).order_by(desc("count")).limit(10).all()
    
    return {
        "crop_stats": [{"name": c[0], "value": c[1]} for c in crop_stats],
        "severity_stats": [{"name": s[0], "value": s[1]} for s in severity_stats],
        "monthly_stats": monthly_stats,
        "top_diseases": [{"name": d[0], "value": d[1]} for d in top_diseases]
    }
