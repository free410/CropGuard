from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from decimal import Decimal
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.yield_record import YieldRecord

router = APIRouter(prefix="/api/yields", tags=["产量预测"])


class YieldRecordCreate(BaseModel):
    crop_name: str
    field_name: Optional[str] = None
    area: Optional[float] = None
    planted_area: Optional[float] = None
    expected_yield: Optional[float] = None
    actual_yield: Optional[float] = None
    yield_unit: str = "kg"
    record_date: Optional[datetime] = None


class YieldRecordResponse(BaseModel):
    id: int
    user_id: int
    crop_name: str
    field_name: Optional[str]
    area: Optional[float]
    planted_area: Optional[float]
    expected_yield: Optional[float]
    actual_yield: Optional[float]
    yield_unit: str
    record_date: Optional[datetime]
    create_time: datetime

    class Config:
        from_attributes = True


# 作物产量参考数据（kg/亩）
YIELD_REFS = {
    "番茄": {"avg": 4000, "unit": "kg/亩"},
    "黄瓜": {"avg": 3500, "unit": "kg/亩"},
    "水稻": {"avg": 550, "unit": "kg/亩"},
    "小麦": {"avg": 400, "unit": "kg/亩"},
    "玉米": {"avg": 600, "unit": "kg/亩"},
    "苹果": {"avg": 2000, "unit": "kg/亩"},
    "葡萄": {"avg": 1500, "unit": "kg/亩"},
    "棉花": {"avg": 280, "unit": "kg/亩"},
    "大豆": {"avg": 180, "unit": "kg/亩"},
    "柑橘": {"avg": 1800, "unit": "kg/亩"},
    "辣椒": {"avg": 2500, "unit": "kg/亩"},
    "茄子": {"avg": 3000, "unit": "kg/亩"},
    "白菜": {"avg": 4000, "unit": "kg/亩"},
    "菠菜": {"avg": 1500, "unit": "kg/亩"},
    "花生": {"avg": 250, "unit": "kg/亩"},
    "红薯": {"avg": 1500, "unit": "kg/亩"},
    "甘蔗": {"avg": 5000, "unit": "kg/亩"},
    "茶叶": {"avg": 100, "unit": "kg/亩"},
    "草莓": {"avg": 1500, "unit": "kg/亩"},
}

# 预置产量记录种子数据
YIELD_SEED = [
    # 番茄
    {"crop_name": "番茄", "field_name": "一号温室", "area": 3.5, "expected_yield": 14000, "actual_yield": 13200, "yield_unit": "kg", "record_date": "2025-03-15"},
    {"crop_name": "番茄", "field_name": "二号温室", "area": 2.8, "expected_yield": 11200, "actual_yield": 11800, "yield_unit": "kg", "record_date": "2025-03-20"},
    {"crop_name": "番茄", "field_name": "智能温室", "area": 1.5, "expected_yield": 6000, "actual_yield": 6250, "yield_unit": "kg", "record_date": "2025-04-05"},
    {"crop_name": "番茄", "field_name": "示范棚", "area": 2.0, "expected_yield": 8000, "actual_yield": 7700, "yield_unit": "kg", "record_date": "2025-04-12"},
    {"crop_name": "番茄", "field_name": "育苗温室", "area": 1.2, "expected_yield": 4800, "actual_yield": 5100, "yield_unit": "kg", "record_date": "2025-04-20"},
    {"crop_name": "番茄", "field_name": "试验温室", "area": 0.8, "expected_yield": 3200, "actual_yield": 3050, "yield_unit": "kg", "record_date": "2025-05-02"},
    {"crop_name": "番茄", "field_name": "节能温室A", "area": 4.0, "expected_yield": 16000, "actual_yield": 17500, "yield_unit": "kg", "record_date": "2025-05-10"},
    {"crop_name": "番茄", "field_name": "节能温室B", "area": 3.6, "expected_yield": 14400, "actual_yield": 13800, "yield_unit": "kg", "record_date": "2025-05-18"},
    {"crop_name": "番茄", "field_name": "有机认证棚", "area": 2.5, "expected_yield": 10000, "actual_yield": 10500, "yield_unit": "kg", "record_date": "2025-06-01"},
    {"crop_name": "番茄", "field_name": "露地A区", "area": 5.0, "expected_yield": 20000, "actual_yield": 18500, "yield_unit": "kg", "record_date": "2025-06-15"},
    {"crop_name": "番茄", "field_name": "露地B区", "area": 4.5, "expected_yield": 18000, "actual_yield": 19200, "yield_unit": "kg", "record_date": "2025-07-01"},
    # 黄瓜
    {"crop_name": "黄瓜", "field_name": "大棚A区", "area": 4.0, "expected_yield": 14000, "actual_yield": 14500, "yield_unit": "kg", "record_date": "2025-02-10"},
    {"crop_name": "黄瓜", "field_name": "大棚B区", "area": 3.2, "expected_yield": 11200, "actual_yield": 10800, "yield_unit": "kg", "record_date": "2025-02-18"},
    {"crop_name": "黄瓜", "field_name": "试验棚", "area": 1.0, "expected_yield": 3500, "actual_yield": 3380, "yield_unit": "kg", "record_date": "2025-03-08"},
    {"crop_name": "黄瓜", "field_name": "温室C区", "area": 2.5, "expected_yield": 8750, "actual_yield": 9100, "yield_unit": "kg", "record_date": "2025-03-15"},
    {"crop_name": "黄瓜", "field_name": "高效棚", "area": 3.8, "expected_yield": 13300, "actual_yield": 14100, "yield_unit": "kg", "record_date": "2025-03-22"},
    {"crop_name": "黄瓜", "field_name": "春作试验田", "area": 2.0, "expected_yield": 7000, "actual_yield": 6800, "yield_unit": "kg", "record_date": "2025-04-05"},
    {"crop_name": "黄瓜", "field_name": "秋作温室", "area": 3.0, "expected_yield": 10500, "actual_yield": 11200, "yield_unit": "kg", "record_date": "2025-08-10"},
    {"crop_name": "黄瓜", "field_name": "越冬棚", "area": 1.8, "expected_yield": 6300, "actual_yield": 5900, "yield_unit": "kg", "record_date": "2025-09-05"},
    {"crop_name": "黄瓜", "field_name": "早春棚", "area": 2.2, "expected_yield": 7700, "actual_yield": 8100, "yield_unit": "kg", "record_date": "2025-02-28"},
    # 水稻
    {"crop_name": "水稻", "field_name": "东湖田", "area": 8.0, "expected_yield": 4400, "actual_yield": 4600, "yield_unit": "kg", "record_date": "2025-10-05"},
    {"crop_name": "水稻", "field_name": "西湖田", "area": 6.5, "expected_yield": 3575, "actual_yield": 3400, "yield_unit": "kg", "record_date": "2025-10-08"},
    {"crop_name": "水稻", "field_name": "盐碱地改良", "area": 5.0, "expected_yield": 2750, "actual_yield": 2600, "yield_unit": "kg", "record_date": "2025-10-15"},
    {"crop_name": "水稻", "field_name": "高产示范田", "area": 10.0, "expected_yield": 5500, "actual_yield": 5800, "yield_unit": "kg", "record_date": "2025-10-20"},
    {"crop_name": "水稻", "field_name": "南方早稻区", "area": 7.5, "expected_yield": 4125, "actual_yield": 4250, "yield_unit": "kg", "record_date": "2025-07-15"},
    {"crop_name": "水稻", "field_name": "北方粳稻区", "area": 9.0, "expected_yield": 4950, "actual_yield": 4800, "yield_unit": "kg", "record_date": "2025-10-01"},
    {"crop_name": "水稻", "field_name": "杂交稻试验", "area": 4.0, "expected_yield": 2200, "actual_yield": 2350, "yield_unit": "kg", "record_date": "2025-09-25"},
    {"crop_name": "水稻", "field_name": "有机稻田", "area": 3.0, "expected_yield": 1650, "actual_yield": 1550, "yield_unit": "kg", "record_date": "2025-10-12"},
    # 小麦
    {"crop_name": "小麦", "field_name": "北坡地", "area": 10.0, "expected_yield": 4000, "actual_yield": 3800, "yield_unit": "kg", "record_date": "2025-06-12"},
    {"crop_name": "小麦", "field_name": "灌区", "area": 12.0, "expected_yield": 4800, "actual_yield": 5100, "yield_unit": "kg", "record_date": "2025-06-20"},
    {"crop_name": "小麦", "field_name": "旱作区", "area": 8.0, "expected_yield": 3200, "actual_yield": 2900, "yield_unit": "kg", "record_date": "2025-06-28"},
    {"crop_name": "小麦", "field_name": "示范农场", "area": 15.0, "expected_yield": 6000, "actual_yield": 6300, "yield_unit": "kg", "record_date": "2025-06-15"},
    {"crop_name": "小麦", "field_name": "盐碱改良地", "area": 5.0, "expected_yield": 2000, "actual_yield": 1750, "yield_unit": "kg", "record_date": "2025-07-01"},
    {"crop_name": "小麦", "field_name": "冬小麦A区", "area": 11.0, "expected_yield": 4400, "actual_yield": 4650, "yield_unit": "kg", "record_date": "2025-06-10"},
    # 玉米
    {"crop_name": "玉米", "field_name": "南山地", "area": 5.0, "expected_yield": 3000, "actual_yield": 3150, "yield_unit": "kg", "record_date": "2025-09-20"},
    {"crop_name": "玉米", "field_name": "示范田", "area": 8.0, "expected_yield": 4800, "actual_yield": 5000, "yield_unit": "kg", "record_date": "2025-09-25"},
    {"crop_name": "玉米", "field_name": "丘陵旱作区", "area": 6.0, "expected_yield": 3600, "actual_yield": 3400, "yield_unit": "kg", "record_date": "2025-09-15"},
    {"crop_name": "玉米", "field_name": "青贮玉米区", "area": 10.0, "expected_yield": 6000, "actual_yield": 5800, "yield_unit": "kg", "record_date": "2025-10-05"},
    {"crop_name": "玉米", "field_name": "甜糯玉米区", "area": 3.0, "expected_yield": 1800, "actual_yield": 1950, "yield_unit": "kg", "record_date": "2025-08-20"},
    {"crop_name": "玉米", "field_name": "试验田", "area": 2.0, "expected_yield": 1200, "actual_yield": 1100, "yield_unit": "kg", "record_date": "2025-09-28"},
    {"crop_name": "玉米", "field_name": "机收示范", "area": 12.0, "expected_yield": 7200, "actual_yield": 7500, "yield_unit": "kg", "record_date": "2025-10-10"},
    # 苹果
    {"crop_name": "苹果", "field_name": "示范园", "area": 4.5, "expected_yield": 9000, "actual_yield": 8750, "yield_unit": "kg", "record_date": "2025-10-01"},
    {"crop_name": "苹果", "field_name": "矮化园", "area": 2.5, "expected_yield": 5000, "actual_yield": 5200, "yield_unit": "kg", "record_date": "2025-09-28"},
    {"crop_name": "苹果", "field_name": "山地果园", "area": 6.0, "expected_yield": 12000, "actual_yield": 11500, "yield_unit": "kg", "record_date": "2025-10-10"},
    {"crop_name": "苹果", "field_name": "红富士区", "area": 3.0, "expected_yield": 6000, "actual_yield": 6350, "yield_unit": "kg", "record_date": "2025-09-20"},
    {"crop_name": "苹果", "field_name": "有机果园", "area": 2.0, "expected_yield": 4000, "actual_yield": 3800, "yield_unit": "kg", "record_date": "2025-10-05"},
    {"crop_name": "苹果", "field_name": "新品种试验园", "area": 1.5, "expected_yield": 3000, "actual_yield": 3200, "yield_unit": "kg", "record_date": "2025-10-15"},
    # 葡萄
    {"crop_name": "葡萄", "field_name": "采摘园", "area": 2.0, "expected_yield": 3000, "actual_yield": 3200, "yield_unit": "kg", "record_date": "2025-08-15"},
    {"crop_name": "葡萄", "field_name": "酿酒葡萄区", "area": 5.0, "expected_yield": 7500, "actual_yield": 7100, "yield_unit": "kg", "record_date": "2025-09-01"},
    {"crop_name": "葡萄", "field_name": "避雨棚", "area": 1.8, "expected_yield": 2700, "actual_yield": 2900, "yield_unit": "kg", "record_date": "2025-08-25"},
    {"crop_name": "葡萄", "field_name": "阳光玫瑰区", "area": 1.2, "expected_yield": 1800, "actual_yield": 1950, "yield_unit": "kg", "record_date": "2025-08-10"},
    {"crop_name": "葡萄", "field_name": "冷棚栽培", "area": 3.0, "expected_yield": 4500, "actual_yield": 4200, "yield_unit": "kg", "record_date": "2025-09-10"},
    # 柑橘
    {"crop_name": "柑橘", "field_name": "山坡地", "area": 6.0, "expected_yield": 10800, "actual_yield": 11200, "yield_unit": "kg", "record_date": "2025-12-01"},
    {"crop_name": "柑橘", "field_name": "脐橙园", "area": 4.0, "expected_yield": 7200, "actual_yield": 7500, "yield_unit": "kg", "record_date": "2025-11-20"},
    {"crop_name": "柑橘", "field_name": "沙糖桔区", "area": 3.0, "expected_yield": 5400, "actual_yield": 5100, "yield_unit": "kg", "record_date": "2025-12-10"},
    {"crop_name": "柑橘", "field_name": "沃柑基地", "area": 5.0, "expected_yield": 9000, "actual_yield": 9350, "yield_unit": "kg", "record_date": "2025-11-25"},
    {"crop_name": "柑橘", "field_name": "生态果园", "area": 2.5, "expected_yield": 4500, "actual_yield": 4300, "yield_unit": "kg", "record_date": "2025-12-05"},
    # 辣椒
    {"crop_name": "辣椒", "field_name": "温室C区", "area": 1.5, "expected_yield": 3750, "actual_yield": 3600, "yield_unit": "kg", "record_date": "2025-04-10"},
    {"crop_name": "辣椒", "field_name": "露地试验田", "area": 2.0, "expected_yield": 5000, "actual_yield": 4800, "yield_unit": "kg", "record_date": "2025-04-18"},
    {"crop_name": "辣椒", "field_name": "朝天椒区", "area": 3.0, "expected_yield": 7500, "actual_yield": 7200, "yield_unit": "kg", "record_date": "2025-05-01"},
    {"crop_name": "辣椒", "field_name": "菜椒大棚", "area": 1.8, "expected_yield": 4500, "actual_yield": 4700, "yield_unit": "kg", "record_date": "2025-04-25"},
    {"crop_name": "辣椒", "field_name": "烘干椒区", "area": 4.0, "expected_yield": 10000, "actual_yield": 9600, "yield_unit": "kg", "record_date": "2025-05-15"},
    # 茄子
    {"crop_name": "茄子", "field_name": "蔬菜基地1号", "area": 1.8, "expected_yield": 5400, "actual_yield": 5600, "yield_unit": "kg", "record_date": "2025-05-05"},
    {"crop_name": "茄子", "field_name": "茄子示范棚", "area": 1.5, "expected_yield": 4500, "actual_yield": 4300, "yield_unit": "kg", "record_date": "2025-05-12"},
    {"crop_name": "茄子", "field_name": "早熟茄子区", "area": 2.0, "expected_yield": 6000, "actual_yield": 6200, "yield_unit": "kg", "record_date": "2025-04-28"},
    {"crop_name": "茄子", "field_name": "露地茄子", "area": 3.0, "expected_yield": 9000, "actual_yield": 8800, "yield_unit": "kg", "record_date": "2025-05-20"},
    # 白菜
    {"crop_name": "白菜", "field_name": "露地A", "area": 2.5, "expected_yield": 10000, "actual_yield": 9500, "yield_unit": "kg", "record_date": "2025-03-28"},
    {"crop_name": "白菜", "field_name": "大白菜区", "area": 3.0, "expected_yield": 12000, "actual_yield": 11500, "yield_unit": "kg", "record_date": "2025-04-05"},
    {"crop_name": "白菜", "field_name": "小拱棚", "area": 1.2, "expected_yield": 4800, "actual_yield": 5100, "yield_unit": "kg", "record_date": "2025-03-15"},
    {"crop_name": "白菜", "field_name": "秋白菜区", "area": 4.0, "expected_yield": 16000, "actual_yield": 15000, "yield_unit": "kg", "record_date": "2025-09-10"},
    {"crop_name": "白菜", "field_name": "有机白菜", "area": 2.0, "expected_yield": 8000, "actual_yield": 8300, "yield_unit": "kg", "record_date": "2025-10-01"},
    # 菠菜
    {"crop_name": "菠菜", "field_name": "小拱棚", "area": 0.8, "expected_yield": 1200, "actual_yield": 1350, "yield_unit": "kg", "record_date": "2025-02-25"},
    {"crop_name": "菠菜", "field_name": "温室水培", "area": 0.5, "expected_yield": 750, "actual_yield": 800, "yield_unit": "kg", "record_date": "2025-03-05"},
    {"crop_name": "菠菜", "field_name": "露地菠菜", "area": 1.0, "expected_yield": 1500, "actual_yield": 1400, "yield_unit": "kg", "record_date": "2025-02-18"},
    {"crop_name": "菠菜", "field_name": "越冬菠菜", "area": 1.5, "expected_yield": 2250, "actual_yield": 2100, "yield_unit": "kg", "record_date": "2025-03-10"},
    # 大豆
    {"crop_name": "大豆", "field_name": "旱田", "area": 5.0, "expected_yield": 900, "actual_yield": 850, "yield_unit": "kg", "record_date": "2025-09-15"},
    {"crop_name": "大豆", "field_name": "示范田", "area": 6.0, "expected_yield": 1080, "actual_yield": 1150, "yield_unit": "kg", "record_date": "2025-09-20"},
    {"crop_name": "大豆", "field_name": "轮作区", "area": 4.0, "expected_yield": 720, "actual_yield": 690, "yield_unit": "kg", "record_date": "2025-09-25"},
    {"crop_name": "大豆", "field_name": "有机大豆", "area": 3.0, "expected_yield": 540, "actual_yield": 580, "yield_unit": "kg", "record_date": "2025-09-18"},
    # 花生
    {"crop_name": "花生", "field_name": "沙地", "area": 3.0, "expected_yield": 750, "actual_yield": 720, "yield_unit": "kg", "record_date": "2025-10-12"},
    {"crop_name": "花生", "field_name": "春花生区", "area": 4.0, "expected_yield": 1000, "actual_yield": 1080, "yield_unit": "kg", "record_date": "2025-09-25"},
    {"crop_name": "花生", "field_name": "夏花生区", "area": 2.5, "expected_yield": 625, "actual_yield": 600, "yield_unit": "kg", "record_date": "2025-10-20"},
    {"crop_name": "花生", "field_name": "高油酸花生", "area": 2.0, "expected_yield": 500, "actual_yield": 530, "yield_unit": "kg", "record_date": "2025-10-05"},
    # 红薯
    {"crop_name": "红薯", "field_name": "坡地", "area": 4.0, "expected_yield": 6000, "actual_yield": 5800, "yield_unit": "kg", "record_date": "2025-11-05"},
    {"crop_name": "红薯", "field_name": "示范田", "area": 5.0, "expected_yield": 7500, "actual_yield": 7800, "yield_unit": "kg", "record_date": "2025-11-15"},
    {"crop_name": "红薯", "field_name": "淀粉红薯区", "area": 6.0, "expected_yield": 9000, "actual_yield": 8700, "yield_unit": "kg", "record_date": "2025-11-20"},
    {"crop_name": "红薯", "field_name": "鲜食红薯", "area": 3.0, "expected_yield": 4500, "actual_yield": 4700, "yield_unit": "kg", "record_date": "2025-11-10"},
    # 甘蔗
    {"crop_name": "甘蔗", "field_name": "糖料基地", "area": 12.0, "expected_yield": 60000, "actual_yield": 58000, "yield_unit": "kg", "record_date": "2025-12-10"},
    {"crop_name": "甘蔗", "field_name": "果蔗区", "area": 5.0, "expected_yield": 25000, "actual_yield": 23500, "yield_unit": "kg", "record_date": "2025-11-25"},
    {"crop_name": "甘蔗", "field_name": "新植蔗区", "area": 8.0, "expected_yield": 40000, "actual_yield": 42000, "yield_unit": "kg", "record_date": "2025-12-05"},
    # 棉花
    {"crop_name": "棉花", "field_name": "兵团农场", "area": 15.0, "expected_yield": 4200, "actual_yield": 4500, "yield_unit": "kg", "record_date": "2025-11-20"},
    {"crop_name": "棉花", "field_name": "机采棉区", "area": 20.0, "expected_yield": 5600, "actual_yield": 5400, "yield_unit": "kg", "record_date": "2025-11-25"},
    {"crop_name": "棉花", "field_name": "有机棉区", "area": 5.0, "expected_yield": 1400, "actual_yield": 1500, "yield_unit": "kg", "record_date": "2025-11-15"},
    {"crop_name": "棉花", "field_name": "长绒棉区", "area": 8.0, "expected_yield": 2240, "actual_yield": 2100, "yield_unit": "kg", "record_date": "2025-11-30"},
    # 草莓
    {"crop_name": "草莓", "field_name": "高架温室", "area": 1.2, "expected_yield": 1800, "actual_yield": 1950, "yield_unit": "kg", "record_date": "2025-04-28"},
    {"crop_name": "草莓", "field_name": "草莓采摘园", "area": 1.0, "expected_yield": 1500, "actual_yield": 1400, "yield_unit": "kg", "record_date": "2025-04-15"},
    {"crop_name": "草莓", "field_name": "促成栽培棚", "area": 0.8, "expected_yield": 1200, "actual_yield": 1350, "yield_unit": "kg", "record_date": "2025-03-20"},
    {"crop_name": "草莓", "field_name": "地栽温室", "area": 1.5, "expected_yield": 2250, "actual_yield": 2400, "yield_unit": "kg", "record_date": "2025-05-05"},
    {"crop_name": "草莓", "field_name": "四季草莓区", "area": 2.0, "expected_yield": 3000, "actual_yield": 2800, "yield_unit": "kg", "record_date": "2025-06-01"},
    # 茶叶
    {"crop_name": "茶叶", "field_name": "茶园", "area": 5.0, "expected_yield": 500, "actual_yield": 480, "yield_unit": "kg", "record_date": "2025-05-20"},
    {"crop_name": "茶叶", "field_name": "高山茶区", "area": 3.0, "expected_yield": 300, "actual_yield": 320, "yield_unit": "kg", "record_date": "2025-04-25"},
    {"crop_name": "茶叶", "field_name": "有机茶园", "area": 4.0, "expected_yield": 400, "actual_yield": 380, "yield_unit": "kg", "record_date": "2025-05-10"},
    {"crop_name": "茶叶", "field_name": "绿茶区", "area": 6.0, "expected_yield": 600, "actual_yield": 570, "yield_unit": "kg", "record_date": "2025-05-30"},
    # 西瓜
    {"crop_name": "西瓜", "field_name": "大田A区", "area": 5.0, "expected_yield": 25000, "actual_yield": 27000, "yield_unit": "kg", "record_date": "2025-07-10"},
    {"crop_name": "西瓜", "field_name": "大田B区", "area": 4.0, "expected_yield": 20000, "actual_yield": 19000, "yield_unit": "kg", "record_date": "2025-07-15"},
    {"crop_name": "西瓜", "field_name": "地膜覆盖", "area": 3.0, "expected_yield": 15000, "actual_yield": 16200, "yield_unit": "kg", "record_date": "2025-07-05"},
    {"crop_name": "西瓜", "field_name": "小西瓜区", "area": 2.0, "expected_yield": 10000, "actual_yield": 9500, "yield_unit": "kg", "record_date": "2025-07-20"},
    # 甜瓜
    {"crop_name": "甜瓜", "field_name": "网纹瓜区", "area": 2.0, "expected_yield": 6000, "actual_yield": 6300, "yield_unit": "kg", "record_date": "2025-06-20"},
    {"crop_name": "甜瓜", "field_name": "哈密瓜区", "area": 3.0, "expected_yield": 9000, "actual_yield": 8500, "yield_unit": "kg", "record_date": "2025-07-01"},
    {"crop_name": "甜瓜", "field_name": "薄皮甜瓜", "area": 1.5, "expected_yield": 4500, "actual_yield": 4800, "yield_unit": "kg", "record_date": "2025-06-15"},
    # 梨
    {"crop_name": "梨", "field_name": "梨园", "area": 5.0, "expected_yield": 15000, "actual_yield": 14500, "yield_unit": "kg", "record_date": "2025-09-01"},
    {"crop_name": "梨", "field_name": "酥梨区", "area": 3.0, "expected_yield": 9000, "actual_yield": 9200, "yield_unit": "kg", "record_date": "2025-08-25"},
    {"crop_name": "梨", "field_name": "皇冠梨区", "area": 4.0, "expected_yield": 12000, "actual_yield": 11500, "yield_unit": "kg", "record_date": "2025-09-10"},
    # 大蒜
    {"crop_name": "大蒜", "field_name": "大蒜基地", "area": 3.0, "expected_yield": 4500, "actual_yield": 4200, "yield_unit": "kg", "record_date": "2025-06-10"},
    {"crop_name": "大蒜", "field_name": "蒜薹蒜头兼作", "area": 2.0, "expected_yield": 3000, "actual_yield": 3150, "yield_unit": "kg", "record_date": "2025-05-25"},
    {"crop_name": "大蒜", "field_name": "独头蒜区", "area": 1.5, "expected_yield": 2250, "actual_yield": 2400, "yield_unit": "kg", "record_date": "2025-06-05"},
    # 土豆
    {"crop_name": "土豆", "field_name": "土豆基地", "area": 6.0, "expected_yield": 15000, "actual_yield": 16200, "yield_unit": "kg", "record_date": "2025-07-20"},
    {"crop_name": "土豆", "field_name": "早熟土豆", "area": 3.0, "expected_yield": 7500, "actual_yield": 7100, "yield_unit": "kg", "record_date": "2025-06-15"},
    {"crop_name": "土豆", "field_name": "淀粉土豆", "area": 8.0, "expected_yield": 20000, "actual_yield": 18500, "yield_unit": "kg", "record_date": "2025-08-05"},
    # 豆角
    {"crop_name": "豆角", "field_name": "豆类大棚", "area": 2.0, "expected_yield": 4000, "actual_yield": 4200, "yield_unit": "kg", "record_date": "2025-05-15"},
    {"crop_name": "豆角", "field_name": "露地豆角", "area": 3.0, "expected_yield": 6000, "actual_yield": 5800, "yield_unit": "kg", "record_date": "2025-06-01"},
    {"crop_name": "豆角", "field_name": "豇豆区", "area": 2.5, "expected_yield": 5000, "actual_yield": 5300, "yield_unit": "kg", "record_date": "2025-05-28"},
    # 南瓜
    {"crop_name": "南瓜", "field_name": "南瓜大田", "area": 4.0, "expected_yield": 12000, "actual_yield": 11500, "yield_unit": "kg", "record_date": "2025-08-15"},
    {"crop_name": "南瓜", "field_name": "贝贝南瓜", "area": 2.0, "expected_yield": 6000, "actual_yield": 6300, "yield_unit": "kg", "record_date": "2025-08-20"},
    # 萝卜
    {"crop_name": "萝卜", "field_name": "萝卜区", "area": 3.0, "expected_yield": 9000, "actual_yield": 8700, "yield_unit": "kg", "record_date": "2025-10-20"},
    {"crop_name": "萝卜", "field_name": "白萝卜", "area": 4.0, "expected_yield": 12000, "actual_yield": 12800, "yield_unit": "kg", "record_date": "2025-10-15"},
    {"crop_name": "萝卜", "field_name": "胡萝卜", "area": 2.5, "expected_yield": 7500, "actual_yield": 7200, "yield_unit": "kg", "record_date": "2025-10-25"},
    # 向日葵
    {"crop_name": "向日葵", "field_name": "油葵区", "area": 5.0, "expected_yield": 1250, "actual_yield": 1300, "yield_unit": "kg", "record_date": "2025-09-05"},
    {"crop_name": "向日葵", "field_name": "食葵区", "area": 4.0, "expected_yield": 800, "actual_yield": 750, "yield_unit": "kg", "record_date": "2025-09-10"},
    # 芝麻
    {"crop_name": "芝麻", "field_name": "芝麻田", "area": 2.0, "expected_yield": 200, "actual_yield": 220, "yield_unit": "kg", "record_date": "2025-09-20"},
    {"crop_name": "芝麻", "field_name": "白芝麻区", "area": 1.5, "expected_yield": 150, "actual_yield": 140, "yield_unit": "kg", "record_date": "2025-09-25"},
]


def seed_yields(db: Session, user_id: int, force: bool = False):
    """初始化产量记录种子数据"""
    from datetime import datetime as dt
    if force:
        db.query(YieldRecord).filter(YieldRecord.user_id == user_id).delete()
        db.commit()
        items = []
        for d in YIELD_SEED:
            record_date = dt.strptime(d["record_date"], "%Y-%m-%d") if isinstance(d["record_date"], str) else d["record_date"]
            items.append(YieldRecord(
                user_id=user_id,
                crop_name=d["crop_name"],
                field_name=d["field_name"],
                area=Decimal(str(d["area"])),
                expected_yield=Decimal(str(d["expected_yield"])),
                actual_yield=Decimal(str(d["actual_yield"])),
                yield_unit=d["yield_unit"],
                record_date=record_date,
            ))
        db.add_all(items)
        db.commit()
        return len(items)
    if db.query(YieldRecord).filter(YieldRecord.user_id == user_id).count() == 0:
        items = []
        for d in YIELD_SEED:
            record_date = dt.strptime(d["record_date"], "%Y-%m-%d") if isinstance(d["record_date"], str) else d["record_date"]
            items.append(YieldRecord(
                user_id=user_id,
                crop_name=d["crop_name"],
                field_name=d["field_name"],
                area=Decimal(str(d["area"])),
                expected_yield=Decimal(str(d["expected_yield"])),
                actual_yield=Decimal(str(d["actual_yield"])),
                yield_unit=d["yield_unit"],
                record_date=record_date,
            ))
        db.add_all(items)
        db.commit()


@router.post("/generate")
def generate_yields(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    count = seed_yields(db, current_user.id, force=True)
    return {"message": f"重置成功，共 {count} 条记录", "count": count}


@router.get("/list")
def list_yields(
    page: int = 1,
    page_size: int = 20,
    crop_name: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    seed_yields(db, current_user.id)
    query = db.query(YieldRecord).filter(YieldRecord.user_id == current_user.id)
    if crop_name:
        query = query.filter(YieldRecord.crop_name.contains(crop_name))
    total = query.count()
    items = query.order_by(YieldRecord.create_time.desc()).offset((page - 1) * page_size).limit(page_size).all()
    return {"total": total, "items": [YieldRecordResponse.model_validate(i) for i in items]}


@router.post("/create")
def create_yield(
    data: YieldRecordCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = YieldRecord(
        user_id=current_user.id,
        crop_name=data.crop_name,
        field_name=data.field_name,
        area=Decimal(str(data.area)) if data.area else None,
        planted_area=Decimal(str(data.planted_area)) if data.planted_area else None,
        expected_yield=Decimal(str(data.expected_yield)) if data.expected_yield else None,
        actual_yield=Decimal(str(data.actual_yield)) if data.actual_yield else None,
        yield_unit=data.yield_unit,
        record_date=data.record_date or datetime.now()
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return {"message": "添加成功", "id": record.id}


@router.get("/stats")
def yield_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    records = db.query(YieldRecord).filter(YieldRecord.user_id == current_user.id).all()
    stats = {}
    for r in records:
        crop = r.crop_name
        if crop not in stats:
            stats[crop] = {"count": 0, "total_area": 0, "total_expected": 0, "total_actual": 0}
        stats[crop]["count"] += 1
        if r.area: stats[crop]["total_area"] += float(r.area)
        if r.expected_yield: stats[crop]["total_expected"] += float(r.expected_yield)
        if r.actual_yield: stats[crop]["total_actual"] += float(r.actual_yield)

    result = []
    for crop, data in stats.items():
        ref = YIELD_REFS.get(crop, {"avg": 0, "unit": "kg/亩"})
        result.append({
            "crop_name": crop,
            "record_count": data["count"],
            "total_area": round(data["total_area"], 2),
            "total_expected_yield": round(data["total_expected"], 2),
            "total_actual_yield": round(data["total_actual"], 2),
            "yield_ref": ref
        })
    return {"stats": result}


@router.delete("/{record_id}")
def delete_yield(
    record_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(YieldRecord).filter(
        YieldRecord.id == record_id, YieldRecord.user_id == current_user.id
    ).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    db.delete(record)
    db.commit()
    return {"message": "删除成功"}
