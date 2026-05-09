from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.pesticide import Pesticide

router = APIRouter(prefix="/api/pesticides", tags=["用药推荐"])


class PesticideResponse(BaseModel):
    id: int
    disease_name: str
    pesticide_name: str
    pesticide_type: Optional[str]
    usage: Optional[str]
    precautions: Optional[str]
    safety_interval: Optional[str]
    create_time: datetime

    class Config:
        from_attributes = True


# 内置农药数据库
PESTICIDE_DB = [
    {"disease_name": "番茄早疫病", "pesticide_name": "代森锰锌", "pesticide_type": "杀菌剂", "usage": "每亩用80%可湿性粉剂150-200g，兑水50-75kg喷雾", "precautions": "不可与铜制剂混用，采收前15天停用", "safety_interval": "15天"},
    {"disease_name": "番茄早疫病", "pesticide_name": "百菌清", "pesticide_type": "杀菌剂", "usage": "每亩用75%可湿性粉剂100-150g，兑水喷雾", "precautions": "对皮肤有轻微刺激，避免接触", "safety_interval": "7天"},
    {"disease_name": "番茄晚疫病", "pesticide_name": "甲霜灵", "pesticide_type": "杀菌剂", "usage": "每亩用25%可湿性粉剂80-100g，兑水50kg喷雾", "precautions": "避免中午高温时施药", "safety_interval": "14天"},
    {"disease_name": "番茄晚疫病", "pesticide_name": "霜脲氰", "pesticide_type": "杀菌剂", "usage": "每亩用50%可湿性粉剂40-50g，兑水喷雾", "precautions": "与其他杀菌剂交替使用", "safety_interval": "10天"},
    {"disease_name": "黄瓜霜霉病", "pesticide_name": "甲霜灵", "pesticide_type": "杀菌剂", "usage": "每亩用25%可湿性粉剂80-100g，兑水50kg喷雾", "precautions": "每隔7-10天喷一次，连喷2-3次", "safety_interval": "14天"},
    {"disease_name": "黄瓜霜霉病", "pesticide_name": "嘧菌酯", "pesticide_type": "杀菌剂", "usage": "每亩用250g/L悬浮剂60-90mL，兑水喷雾", "precautions": "对鱼类有毒，避免污染水源", "safety_interval": "7天"},
    {"disease_name": "黄瓜白粉病", "pesticide_name": "三唑酮", "pesticide_type": "杀菌剂", "usage": "每亩用20%可湿性粉剂50-75g，兑水50kg喷雾", "precautions": "避免连续使用，以防产生抗药性", "safety_interval": "20天"},
    {"disease_name": "黄瓜白粉病", "pesticide_name": "嘧菌酯", "pesticide_type": "杀菌剂", "usage": "每亩用250g/L悬浮剂60-90mL，兑水喷雾", "precautions": "对蜜蜂有毒，花期慎用", "safety_interval": "7天"},
    {"disease_name": "水稻稻瘟病", "pesticide_name": "三环唑", "pesticide_type": "杀菌剂", "usage": "每亩用75%可湿性粉剂20-30g，兑水50kg喷雾", "precautions": "孕穗期和齐穗期各喷一次效果最佳", "safety_interval": "21天"},
    {"disease_name": "水稻稻瘟病", "pesticide_name": "富士一号（稻瘟灵）", "pesticide_type": "杀菌剂", "usage": "每亩用40%乳油75-100mL，兑水喷雾", "precautions": "兼治穗颈瘟效果显著", "safety_interval": "21天"},
    {"disease_name": "水稻纹枯病", "pesticide_name": "井冈霉素", "pesticide_type": "杀菌剂", "usage": "每亩用5%水剂150-200mL，兑水50kg喷雾", "precautions": "可与多种农药混用，低毒安全", "safety_interval": "14天"},
    {"disease_name": "小麦锈病", "pesticide_name": "三唑酮", "pesticide_type": "杀菌剂", "usage": "每亩用20%可湿性粉剂50-75g，兑水喷雾", "precautions": "孕穗期用药效果最佳", "safety_interval": "20天"},
    {"disease_name": "小麦锈病", "pesticide_name": "丙环唑", "pesticide_type": "杀菌剂", "usage": "每亩用250g/L乳油30-40mL，兑水喷雾", "precautions": "对皮肤有刺激，佩戴防护用品", "safety_interval": "28天"},
    {"disease_name": "小麦赤霉病", "pesticide_name": "多菌灵", "pesticide_type": "杀菌剂", "usage": "每亩用50%可湿性粉剂100g，兑水喷雾", "precautions": "花期喷施效果最佳", "safety_interval": "30天"},
    {"disease_name": "玉米大斑病", "pesticide_name": "多菌灵", "pesticide_type": "杀菌剂", "usage": "每亩用50%可湿性粉剂100g，兑水50kg喷雾", "precautions": "大喇叭口期和抽雄期各喷一次", "safety_interval": "30天"},
    {"disease_name": "玉米螟虫", "pesticide_name": "Bt制剂（苏云金杆菌）", "pesticide_type": "生物农药", "usage": "每亩用16000IU/mg可湿性粉剂100-150g，兑水喷雾", "precautions": "对天敌安全，绿色环保", "safety_interval": "无残留"},
    {"disease_name": "苹果腐烂病", "pesticide_name": "福美砷", "pesticide_type": "杀菌剂", "usage": "刮除病斑后涂抹3-5倍液", "precautions": "剧毒农药，孕妇禁止接触", "safety_interval": "60天"},
    {"disease_name": "葡萄霜霉病", "pesticide_name": "甲霜灵", "pesticide_type": "杀菌剂", "usage": "每亩用25%可湿性粉剂80-100g，兑水喷雾", "precautions": "雨后及时喷药预防", "safety_interval": "14天"},
    {"disease_name": "葡萄霜霉病", "pesticide_name": "烯酰吗啉", "pesticide_type": "杀菌剂", "usage": "每亩用50%可湿性粉剂30-40g，兑水喷雾", "precautions": "与保护性杀菌剂配合使用", "safety_interval": "14天"},
    {"disease_name": "柑橘溃疡病", "pesticide_name": "波尔多液", "pesticide_type": "保护性杀菌剂", "usage": "硫酸铜:生石灰:水=1:1:100比例配制", "precautions": "高温干旱季节禁用", "safety_interval": "15天"},
    {"disease_name": "柑橘溃疡病", "pesticide_name": "农用链霉素", "pesticide_type": "抗菌素", "usage": "每亩用72%可溶性粉剂15-25g，兑水喷雾", "precautions": "现配现用，不可久置", "safety_interval": "7天"},
    {"disease_name": "棉花枯萎病", "pesticide_name": "多菌灵", "pesticide_type": "杀菌剂", "usage": "每亩用50%可湿性粉剂200g，兑水灌根", "precautions": "苗期灌根效果较好", "safety_interval": "30天"},
    {"disease_name": "健康（无病害）", "pesticide_name": "无需用药", "pesticide_type": "预防为主", "usage": "保持良好田间管理即可", "precautions": "定期观察，发现病害及时防治", "safety_interval": "无"},
]


def init_pesticides(db: Session, force: bool = False):
    """初始化农药数据库"""
    if force:
        db.query(Pesticide).delete()
        db.commit()
        items = [Pesticide(**item) for item in PESTICIDE_DB]
        db.add_all(items)
        db.commit()
        return len(items)
    if db.query(Pesticide).count() == 0:
        items = [Pesticide(**item) for item in PESTICIDE_DB]
        db.add_all(items)
        db.commit()


@router.post("/generate")
def generate_pesticides(
    db: Session = Depends(get_db)
):
    count = init_pesticides(db, force=True)
    return {"message": f"重置成功，共 {count} 条农药记录", "count": count}


@router.get("/list", response_model=List[PesticideResponse])
def list_pesticides(
    disease_name: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    init_pesticides(db)
    query = db.query(Pesticide)
    if disease_name:
        # 支持三种搜索方式：病害名、作物名、作物+病害名
        keyword = disease_name.strip()
        # 去掉可能的"病害"后缀
        keyword = keyword.replace("病害", "")
        query = query.filter(
            (Pesticide.disease_name.contains(keyword))
            | (Pesticide.disease_name.contains(keyword.replace("晚疫病", "晚疫病").replace("早疫病", "早疫病")))
            # 也支持只输入作物名
            | (Pesticide.disease_name.startswith(keyword))
        )
    return query.all()


@router.get("/{pesticide_id}", response_model=PesticideResponse)
def get_pesticide(
    pesticide_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    pesticide = db.query(Pesticide).filter(Pesticide.id == pesticide_id).first()
    if not pesticide:
        raise HTTPException(status_code=404, detail="农药记录不存在")
    return pesticide
