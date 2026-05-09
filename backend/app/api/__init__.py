from app.api.auth import router as auth_router
from app.api.user import router as user_router
from app.api.detect import router as detect_router
from app.api.record import router as record_router
from app.api.disease import router as disease_router
from app.api.statistics import router as statistics_router
from app.api.feedback import router as feedback_router
from app.api.alert import router as alert_router
from app.api.pesticide import router as pesticide_router
from app.api.yield_record import router as yield_router
from app.api.farm_calendar import router as calendar_router
from app.api.field import router as field_router
from app.api.notification import router as notification_router
from app.api.favorite import router as favorite_router
from app.api.operation_log import router as log_router

__all__ = [
    "auth_router", "user_router", "detect_router", "record_router",
    "disease_router", "statistics_router", "feedback_router",
    "alert_router", "pesticide_router", "yield_router",
    "calendar_router", "field_router", "notification_router",
    "favorite_router", "log_router"
]
