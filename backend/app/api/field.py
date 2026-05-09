from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from decimal import Decimal
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.field import Field

router = APIRouter(prefix="/api/fields", tags=["地块管理"])


class FieldCreate(BaseModel):
    field_name: str
    area: Optional[float] = None
    location: Optional[str] = None
    crop_name: Optional[str] = None
    soil_type: Optional[str] = None
    description: Optional[str] = None


class FieldResponse(BaseModel):
    id: int
    user_id: int
    field_name: str
    area: Optional[float]
    location: Optional[str]
    crop_name: Optional[str]
    soil_type: Optional[str]
    description: Optional[str]
    create_time: datetime

    class Config:
        from_attributes = True


# 预设地块数据
PRESET_FIELDS = [
    {"field_name": "一号温室大棚", "area": 2.5, "location": "村东头", "crop_name": "番茄", "soil_type": "壤土", "description": "新建日光温室，配备滴灌系统"},
    {"field_name": "二号露天菜地", "area": 5.0, "location": "村南", "crop_name": "黄瓜", "soil_type": "沙壤土", "description": "露地栽培，春季主产区"},
    {"field_name": "水稻试验田", "area": 10.0, "location": "村西河畔", "crop_name": "水稻", "soil_type": "黏土", "description": "优质水稻种植区"},
    {"field_name": "山地果园", "area": 8.0, "location": "村北山坡", "crop_name": "苹果", "soil_type": "沙质土", "description": "山地果园，采光充足"},
    {"field_name": "葡萄采摘园", "area": 3.5, "location": "镇北", "crop_name": "葡萄", "soil_type": "壤土", "description": "休闲采摘一体化葡萄园"},
    {"field_name": "柑橘示范园", "area": 6.0, "location": "山坡地", "crop_name": "柑橘", "soil_type": "红壤土", "description": "品种改良示范园"},
    {"field_name": "智能温室A区", "area": 1.2, "location": "农业园区", "crop_name": "草莓", "soil_type": "沙壤土", "description": "高架草莓栽培，配备温控系统"},
    {"field_name": "蔬菜基地1号", "area": 4.0, "location": "产业园区", "crop_name": "辣椒", "soil_type": "壤土", "description": "商品蔬菜种植基地"},
    {"field_name": "小麦种植区", "area": 15.0, "location": "平原区", "crop_name": "小麦", "soil_type": "壤土", "description": "优质小麦主产区"},
    {"field_name": "玉米高产田", "area": 8.5, "location": "南坡地", "crop_name": "玉米", "soil_type": "沙质土", "description": "饲料玉米连片种植"},
    {"field_name": "大豆试验田", "area": 5.0, "location": "旱作区", "crop_name": "大豆", "soil_type": "壤土", "description": "大豆品种对比试验"},
    {"field_name": "棉花示范地", "area": 12.0, "location": "兵团农场", "crop_name": "棉花", "soil_type": "黏土", "description": "机采棉标准化种植"},
    {"field_name": "有机菜园", "area": 1.5, "location": "农家乐", "crop_name": "白菜", "soil_type": "沙壤土", "description": "有机认证蔬菜种植"},
    {"field_name": "茶园试验区", "area": 4.5, "location": "丘陵地带", "crop_name": "茶叶", "soil_type": "酸性土", "description": "高山有机茶园"},
    {"field_name": "花生种植带", "area": 6.5, "location": "沙质区", "crop_name": "花生", "soil_type": "沙质土", "description": "沙地花生高产示范区"},
    {"field_name": "红薯窖藏基地", "area": 3.0, "location": "山坡地", "crop_name": "红薯", "soil_type": "沙壤土", "description": "商品红薯储存型种植"},
    {"field_name": "茄子大棚", "area": 2.0, "location": "大棚区B", "crop_name": "茄子", "soil_type": "壤土", "description": "反季节茄子栽培"},
    {"field_name": "甘蔗原料基地", "area": 20.0, "location": "糖厂附近", "crop_name": "甘蔗", "soil_type": "黏土", "description": "糖料作物连片种植"},
    {"field_name": "温室育苗区", "area": 0.8, "location": "农业园区", "crop_name": "番茄", "soil_type": "营养土", "description": "种苗培育与嫁接"},
    {"field_name": "春播试验田", "area": 5.5, "location": "农科所", "crop_name": "玉米", "soil_type": "壤土", "description": "玉米新品种展示"},
    {"field_name": "水稻高产创建", "area": 8.0, "location": "灌区", "crop_name": "水稻", "soil_type": "黏土", "description": "超级稻百亩示范方"},
    {"field_name": "生态果园", "area": 7.0, "location": "郊区", "crop_name": "苹果", "soil_type": "壤土", "description": "绿色食品认证果园"},
    {"field_name": "早熟西瓜地", "area": 4.0, "location": "沙地", "crop_name": "西瓜", "soil_type": "沙质土", "description": "早熟西瓜套种模式"},
    {"field_name": "茄子实验棚", "area": 1.8, "location": "试验站", "crop_name": "茄子", "soil_type": "壤土", "description": "茄子嫁接砧木筛选"},
    {"field_name": "冬季蔬菜棚", "area": 1.0, "location": "园区", "crop_name": "菠菜", "soil_type": "沙壤土", "description": "越冬茬叶菜生产"},
]


@router.get("/list")
def list_fields(
    page: int = 1,
    page_size: int = 12,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    total = db.query(Field).filter(Field.user_id == current_user.id).count()
    items = db.query(Field).filter(Field.user_id == current_user.id).order_by(Field.create_time.desc()).offset((page - 1) * page_size).limit(page_size).all()
    return {"items": [FieldResponse.model_validate(i) for i in items], "total": total}


@router.post("/create")
def create_field(
    data: FieldCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    field = Field(
        user_id=current_user.id,
        field_name=data.field_name,
        area=Decimal(str(data.area)) if data.area else None,
        location=data.location,
        crop_name=data.crop_name,
        soil_type=data.soil_type,
        description=data.description
    )
    db.add(field)
    db.commit()
    db.refresh(field)
    return {"message": "添加成功", "id": field.id}


@router.put("/{field_id}")
def update_field(
    field_id: int,
    data: FieldCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    field = db.query(Field).filter(Field.id == field_id, Field.user_id == current_user.id).first()
    if not field:
        raise HTTPException(status_code=404, detail="地块不存在")
    field.field_name = data.field_name
    field.area = Decimal(str(data.area)) if data.area else None
    field.location = data.location
    field.crop_name = data.crop_name
    field.soil_type = data.soil_type
    field.description = data.description
    db.commit()
    return {"message": "更新成功"}


@router.delete("/{field_id}")
def delete_field(
    field_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    field = db.query(Field).filter(Field.id == field_id, Field.user_id == current_user.id).first()
    if not field:
        raise HTTPException(status_code=404, detail="地块不存在")
    db.delete(field)
    db.commit()
    return {"message": "删除成功"}


@router.post("/generate")
def generate_preset_fields(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    existing = db.query(Field).filter(Field.user_id == current_user.id).all()
    if existing:
        # 已有数据则先清空再重新插入
        for f in existing:
            db.delete(f)
        db.commit()

    fields = [Field(user_id=current_user.id, **f) for f in PRESET_FIELDS]
    db.add_all(fields)
    db.commit()
    return {"message": "重置成功", "count": len(fields)}
