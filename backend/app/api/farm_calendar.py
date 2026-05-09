from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.farm_calendar import FarmCalendar

router = APIRouter(prefix="/api/calendar", tags=["农事日历"])


class CalendarEventCreate(BaseModel):
    title: str
    content: Optional[str] = None
    crop_name: Optional[str] = None
    event_type: Optional[str] = None
    event_date: datetime
    is_public: int = 1


class CalendarEventResponse(BaseModel):
    id: int
    user_id: int
    title: str
    content: Optional[str]
    crop_name: Optional[str]
    event_type: Optional[str]
    event_date: Optional[datetime]
    is_done: int
    is_public: int
    create_time: datetime

    class Config:
        from_attributes = True


# 预设农事数据
PRESET_EVENTS = [
    {"title": "番茄播种", "content": "春季温室育苗，注意保温保湿", "crop_name": "番茄", "event_type": "播种", "event_date": datetime(2026, 3, 15, 9, 0)},
    {"title": "黄瓜定植", "content": "移栽前炼苗，定植后浇透定根水", "crop_name": "黄瓜", "event_type": "定植", "event_date": datetime(2026, 4, 10, 8, 0)},
    {"title": "番茄第一次追肥", "content": "以氮肥为主，促进植株生长", "crop_name": "番茄", "event_type": "施肥", "event_date": datetime(2026, 5, 1, 7, 0)},
    {"title": "番茄晚疫病防治", "content": "喷洒甲霜灵或百菌清预防晚疫病", "crop_name": "番茄", "event_type": "防治", "event_date": datetime(2026, 5, 20, 8, 0)},
    {"title": "水稻插秧", "content": "浅水插秧，插后及时灌水护苗", "crop_name": "水稻", "event_type": "播种", "event_date": datetime(2026, 6, 1, 6, 0)},
    {"title": "小麦收获", "content": "蜡熟末期及时收割，避免落粒", "crop_name": "小麦", "event_type": "收获", "event_date": datetime(2026, 6, 15, 7, 0)},
    {"title": "柑橘秋梢管理", "content": "修剪秋梢，追施壮果肥", "crop_name": "柑橘", "event_type": "管理", "event_date": datetime(2026, 8, 20, 9, 0)},
    {"title": "玉米大喇叭口期追肥", "content": "深施尿素，配合中耕培土", "crop_name": "玉米", "event_type": "施肥", "event_date": datetime(2026, 7, 1, 7, 0)},
    {"title": "大棚葡萄揭膜", "content": "气温稳定后揭膜，加强通风", "crop_name": "葡萄", "event_type": "管理", "event_date": datetime(2026, 4, 25, 8, 0)},
    {"title": "棉花打顶", "content": "7月中旬前完成打顶，促进早铃", "crop_name": "棉花", "event_type": "管理", "event_date": datetime(2026, 7, 15, 7, 0)},
]


@router.get("/list")
def list_events(
    month: Optional[int] = None,
    year: Optional[int] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(FarmCalendar).filter(
        FarmCalendar.user_id == current_user.id,
        FarmCalendar.is_public == 1
    )
    if month and year:
        start = datetime(year, month, 1)
        if month == 12:
            end = datetime(year + 1, 1, 1)
        else:
            end = datetime(year, month + 1, 1)
        query = query.filter(FarmCalendar.event_date >= start, FarmCalendar.event_date < end)
    elif year:
        query = query.filter(
            FarmCalendar.event_date >= datetime(year, 1, 1),
            FarmCalendar.event_date < datetime(year + 1, 1, 1)
        )
    items = query.order_by(FarmCalendar.event_date.asc()).all()
    return {"items": [CalendarEventResponse.model_validate(i) for i in items]}


@router.post("/create")
def create_event(
    data: CalendarEventCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    event = FarmCalendar(
        user_id=current_user.id,
        title=data.title,
        content=data.content,
        crop_name=data.crop_name,
        event_type=data.event_type,
        event_date=data.event_date,
        is_public=data.is_public
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return {"message": "添加成功", "id": event.id}


@router.post("/toggle-done/{event_id}")
def toggle_done(
    event_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    event = db.query(FarmCalendar).filter(
        FarmCalendar.id == event_id, FarmCalendar.user_id == current_user.id
    ).first()
    if not event:
        raise HTTPException(status_code=404, detail="事件不存在")
    event.is_done = 1 if event.is_done == 0 else 0
    db.commit()
    return {"message": "已更新", "is_done": event.is_done}


@router.post("/generate")
def generate_preset_events(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if db.query(FarmCalendar).filter(FarmCalendar.user_id == current_user.id).count() > 0:
        return {"message": "已存在预设事件"}

    year = datetime.now().year
    events = []
    for preset in PRESET_EVENTS:
        # 使用当前年份重新计算日期
        event_date = preset["event_date"].replace(year=year)
        events.append(FarmCalendar(
            user_id=current_user.id,
            title=preset["title"],
            content=preset["content"],
            crop_name=preset["crop_name"],
            event_type=preset["event_type"],
            event_date=event_date,
            is_public=1
        ))
    db.add_all(events)
    db.commit()
    return {"message": "生成成功", "count": len(events)}


@router.delete("/{event_id}")
def delete_event(
    event_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    event = db.query(FarmCalendar).filter(
        FarmCalendar.id == event_id, FarmCalendar.user_id == current_user.id
    ).first()
    if not event:
        raise HTTPException(status_code=404, detail="事件不存在")
    db.delete(event)
    db.commit()
    return {"message": "删除成功"}
