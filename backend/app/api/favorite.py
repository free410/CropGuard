from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.favorite import Favorite
from app.models.disease import Disease
from app.models.record import DetectRecord

router = APIRouter(prefix="/api/favorites", tags=["我的收藏"])


class FavoriteResponse(BaseModel):
    id: int
    user_id: int
    disease_id: Optional[int]
    record_id: Optional[int]
    create_time: datetime
    # 附加展示字段（前端渲染用）
    title: Optional[str] = None        # 病害名或作物名
    subtitle: Optional[str] = None     # 作物名或识别时间
    image_url: Optional[str] = None     # 缩略图

    class Config:
        from_attributes = True


@router.get("/list")
def list_favorites(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    items = db.query(Favorite).filter(Favorite.user_id == current_user.id).order_by(Favorite.create_time.desc()).all()

    result = []
    for fav in items:
        resp = FavoriteResponse.model_validate(fav)
        if fav.disease_id:
            disease = db.query(Disease).filter(Disease.id == fav.disease_id).first()
            if disease:
                resp.title = disease.disease_name
                resp.subtitle = disease.crop_name
        elif fav.record_id:
            record = db.query(DetectRecord).filter(DetectRecord.id == fav.record_id).first()
            if record:
                resp.title = f"{record.crop_name} - {record.disease_name}"
                resp.subtitle = record.create_time.strftime("%Y-%m-%d %H:%M") if record.create_time else ""
                resp.image_url = record.image_url
        result.append(resp)

    return {"items": result}


@router.post("/add")
def add_favorite(
    disease_id: Optional[int] = None,
    record_id: Optional[int] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if not disease_id and not record_id:
        raise HTTPException(status_code=400, detail="必须提供 disease_id 或 record_id")
    existing = db.query(Favorite).filter(
        Favorite.user_id == current_user.id,
        Favorite.disease_id == disease_id,
        Favorite.record_id == record_id
    ).first()
    if existing:
        return {"message": "已收藏"}
    fav = Favorite(user_id=current_user.id, disease_id=disease_id, record_id=record_id)
    db.add(fav)
    db.commit()
    return {"message": "收藏成功", "id": fav.id}


@router.delete("/{fav_id}")
def remove_favorite(
    fav_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    fav = db.query(Favorite).filter(Favorite.id == fav_id, Favorite.user_id == current_user.id).first()
    if not fav:
        raise HTTPException(status_code=404, detail="收藏不存在")
    db.delete(fav)
    db.commit()
    return {"message": "已取消收藏"}
