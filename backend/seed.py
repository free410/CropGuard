"""
一次性种子数据脚本 - 填充所有表的数据
运行方式: python seed.py
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from datetime import datetime, timedelta
from decimal import Decimal
import random

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import bcrypt

from app.core.config import settings
from app.core.database import Base
from app.models.user import User
from app.models.disease import Disease
from app.models.record import DetectRecord
from app.models.feedback import Feedback
from app.models.alert import Alert
from app.models.pesticide import Pesticide
from app.models.yield_record import YieldRecord
from app.models.farm_calendar import FarmCalendar
from app.models.field import Field
from app.models.notification import Notification
from app.models.favorite import Favorite
from app.models.operation_log import OperationLog

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True, connect_args={"charset": "utf8mb4"})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
session = SessionLocal()

# ===== 真实作物与病害数据 =====
CROPS = ["水稻", "小麦", "玉米", "番茄", "黄瓜", "辣椒", "茄子", "苹果", "葡萄", "柑橘", "大豆", "棉花"]

CROP_PINYIN = {
    "水稻": "shuidao", "小麦": "xiaomai", "玉米": "yumi", "番茄": "fanqie",
    "黄瓜": "huanggua", "辣椒": "lajiao", "茄子": "qiezi", "苹果": "pingguo",
    "葡萄": "putao", "柑橘": "ganju", "大豆": "dadou", "棉花": "mianhua",
}

DISEASE_PINYIN = {
    "稻瘟病": "daowenbing", "白叶枯病": "baiyekubing", "纹枯病": "wenkubing",
    "稻曲病": "daoqubing", "胡麻斑病": "humabanbing", "细菌性条斑病": "xijunxingtiaobanbing",
    "赤霉病": "chimeibing", "白粉病": "baifenbing", "锈病": "xiubing",
    "根腐病": "genfubing", "黑穗病": "heisuibing", "大斑病": "dabanbing",
    "小斑病": "xiaobanbing", "丝黑穗病": "siheisuibing", "茎腐病": "jingfubing",
    "早疫病": "zaoyibing", "晚疫病": "wanyibing", "灰霉病": "huimeibing",
    "叶霉病": "yemeibing", "病毒病": "bingdubing", "溃疡病": "kuiyangbing",
    "霜霉病": "shuangmeibing", "枯萎病": "kuweibing", "角斑病": "jiaobanbing",
    "疫病": "yibing", "炭疽病": "tanjubing", "青枯病": "qingkubing",
    "黄萎病": "huangweibing", "褐纹病": "hewenbing", "绵疫病": "mianyibing",
    "腐烂病": "fulanbing", "轮纹病": "lunwenbing", "斑点落叶病": "bandianluoyebing",
    "白腐病": "baifubing", "黑痘病": "heidoubing", "褐斑病": "heibanbing",
    "黄龙病": "huanglongbing", "疮痂病": "chuangjiabing", "树脂病": "shuzhibing",
    "煤污病": "meiwubing", "花叶病": "huayebing", "菌核病": "jjunhebing",
    "孢囊线虫病": "baonangxianchongbing", "铃病": "lingbing", "红腐病": "hongfubing",
    "黑根腐病": "heigenfubing",
}

def to_pinyin(name):
    return DISEASE_PINYIN.get(name, name)
CROP_DISEASES = {
    "水稻": ["稻瘟病", "白叶枯病", "纹枯病", "稻曲病", "胡麻斑病", "细菌性条斑病"],
    "小麦": ["赤霉病", "白粉病", "锈病", "纹枯病", "根腐病", "黑穗病"],
    "玉米": ["大斑病", "小斑病", "锈病", "纹枯病", "丝黑穗病", "茎腐病"],
    "番茄": ["早疫病", "晚疫病", "灰霉病", "叶霉病", "病毒病", "溃疡病"],
    "黄瓜": ["霜霉病", "白粉病", "灰霉病", "枯萎病", "病毒病", "角斑病"],
    "辣椒": ["疫病", "病毒病", "炭疽病", "灰霉病", "白粉病", "青枯病"],
    "茄子": ["黄萎病", "枯萎病", "褐纹病", "灰霉病", "绵疫病", "病毒病"],
    "苹果": ["腐烂病", "轮纹病", "斑点落叶病", "锈病", "炭疽病", "白粉病"],
    "葡萄": ["霜霉病", "白腐病", "黑痘病", "褐斑病", "灰霉病", "炭疽病"],
    "柑橘": ["溃疡病", "黄龙病", "炭疽病", "疮痂病", "树脂病", "煤污病"],
    "大豆": ["花叶病", "霜霉病", "锈病", "根腐病", "菌核病", "孢囊线虫病"],
    "棉花": ["枯萎病", "黄萎病", "铃病", "褐斑病", "红腐病", "黑根腐病"],
}

DISEASE_TYPES = {
    "真菌性病害": ["稻瘟病", "白叶枯病", "纹枯病", "大斑病", "小斑病", "早疫病", "晚疫病", "灰霉病", "霜霉病", "白粉病", "锈病", "炭疽病", "黑痘病", "黑穗病"],
    "细菌性病害": ["细菌性条斑病", "溃疡病", "青枯病", "角斑病", "软腐病", "叶斑病"],
    "病毒性病害": ["病毒病", "花叶病", "黄龙病", "曲叶病", "条纹花叶病"],
    "生理病害": ["根腐病", "茎腐病", "日灼病", "缺素症", "冻害", "热害"],
}

SEVERITIES = ["轻度", "中度", "重度"]
RISK_LEVELS = ["低风险", "中风险", "高风险"]
NOTIFY_TYPES = ["system", "warning", "reminder"]
EVENT_TYPES = ["播种", "施肥", "灌溉", "防治", "收获", "整地", "排水"]
SOIL_TYPES = ["壤土", "沙壤土", "黏土", "沙土", "盐碱土"]
PESTICIDE_TYPES = ["杀菌剂", "杀虫剂", "除草剂", "植物生长调节剂"]

def rnd(items):
    return random.choice(items)

def rnd_date(days_ago=30, days_range=60):
    return datetime.now() - timedelta(days=random.randint(days_ago, days_range))

def rnd_decimal(low=1.0, high=100.0, places=2):
    return Decimal(str(round(random.uniform(low, high), places)))

def days_ago(n):
    return datetime.now() - timedelta(days=n)

# ===== 清空所有表 =====
print("正在清空所有表...")
for table in reversed(Base.metadata.sorted_tables):
    session.execute(table.delete())
session.commit()
print("清空完成。")

# ===== 1. 创建用户 =====
print("创建用户...")
def hash_pw(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')


admin = User(username="admin", password_hash=hash_pw("admin123"), phone="13800000001", role="admin", status="active")
user1 = User(username="张三", password_hash=hash_pw("123456"), phone="13800000002", role="user", status="active")
user2 = User(username="李四", password_hash=hash_pw("123456"), phone="13800000003", role="user", status="active")
user3 = User(username="王五", password_hash=hash_pw("123456"), phone="13800000004", role="user", status="active")
user4 = User(username="赵六", password_hash=hash_pw("123456"), phone="13800000005", role="user", status="inactive")
users = [admin, user1, user2, user3, user4]
session.add_all(users)
session.commit()
print(f"  创建了 {len(users)} 个用户")

# ===== 2. 创建病害知识库 =====
print("创建病害知识库...")
diseases = []
for crop, disease_list in CROP_DISEASES.items():
    for disease_name in disease_list:
        dtype = next((t for t, ds in DISEASE_TYPES.items() if disease_name in ds), "真菌性病害")
        diseases.append(Disease(
            crop_name=crop,
            disease_name=disease_name,
            disease_type=dtype,
            symptom=f"叶片出现{rnd(['黄褐色', '灰白色', '黑色', '淡绿色'])}斑点，{rnd(['逐渐扩大', '密集分布', '沿叶脉发展'])}，严重时整株枯死。",
            cause=f"由{rnd(['真菌', '细菌', '病毒'])}引起，{rnd(['高温高湿', '低温阴雨', '土壤排水不良', '植株抗性下降'])}条件下易发生。",
            prevention=f"1. 选择抗病品种；2. 加强田间管理，合理施肥；3. 发现病株及时清除；4. 发病期喷洒对应药剂，每7-10天一次。",
            image_url=f"/uploads/diseases/{CROP_PINYIN.get(crop, crop)}_{to_pinyin(disease_name)}.jpg",
            create_time=rnd_date(180, 365)
        ))
session.add_all(diseases)
session.commit()
print(f"  创建了 {len(diseases)} 条病害记录")

# ===== 3. 创建农药数据 =====
print("创建农药数据...")
pesticides = []
for crop, disease_list in CROP_DISEASES.items():
    for disease_name in disease_list[:3]:  # 每种病害2-3种农药
        for idx in range(random.randint(1, 3)):
            ptype = rnd(PESTICIDE_TYPES)
            pesticides.append(Pesticide(
                disease_name=disease_name,
                pesticide_name=f"{rnd(['多菌灵', '代森锰锌', '甲基托布津', '百菌清', '嘧菌酯', '苯醚甲环唑', '吡虫啉', '啶虫脒', '氯氟氰菊酯', '阿维菌素', '甲霜灵', '烯酰吗啉'])} {rnd(['可湿性粉剂', '悬浮剂', '乳油', '水分散粒剂'])}",
                pesticide_type=ptype,
                usage=f"每亩用量{rnd(['30-50ml', '50-80g', '80-100ml', '100-150g'])}，兑水{rnd(['30-50L', '50-75L'])}均匀喷雾，每隔{rnd(['7', '10', '14'])}天喷一次，连续{rnd(['2', '3'])}次。",
                precautions=f"1. 避免在高温强光时施药；2. 对鱼虾蜜蜂有毒，施药时注意环境保护；3. 与其他农药混用需先做小面积试验；4. 孕妇及儿童禁止接触。",
                safety_interval=f"{rnd(['7', '10', '14', '21'])}天",
                create_time=rnd_date(90, 200)
            ))
session.add_all(pesticides)
session.commit()
print(f"  创建了 {len(pesticides)} 条农药记录")

# ===== 4. 创建识别记录 =====
print("创建识别记录...")
records = []
normal_users = [admin, user1, user2, user3, user4]
total_records = 0
for u in normal_users:
    num_records = random.randint(15, 30)
    for _ in range(num_records):
        crop = rnd(CROPS)
        disease = rnd(CROP_DISEASES[crop])
        conf = round(random.uniform(65.0, 99.5), 2)
        sev = "重度" if conf >= 88 else ("中度" if conf >= 75 else "轻度")
        records.append(DetectRecord(
            user_id=u.id,
            image_url=f"/uploads/records/{total_records}.jpg",
            crop_name=crop,
            disease_name=disease,
            confidence=Decimal(str(conf)),
            severity=sev,
            suggestion=f"建议立即使用{rnd(['多菌灵', '代森锰锌', '甲基托布津'])}可湿性粉剂进行防治，每隔7天喷洒一次，连续2-3次。注意加强田间通风透光，适当减少氮肥施用量。",
            create_time=rnd_date(1, 60)
        ))
        total_records += 1
session.add_all(records)
session.commit()
print(f"  创建了 {len(records)} 条识别记录")

# ===== 5. 创建预警记录 =====
print("创建预警...")
alerts = []
for u in normal_users:
    for _ in range(random.randint(2, 5)):
        crop = rnd(CROPS)
        disease = rnd(CROP_DISEASES[crop])
        alerts.append(Alert(
            user_id=u.id,
            crop_name=crop,
            disease_name=disease,
            risk_level=rnd(RISK_LEVELS),
            description=f"检测到{u.username}的{crop}出现{disease}症状，建议立即检查田间情况并采取防治措施。近期天气{rnd(['多雨', '高温高湿', '昼夜温差大'])}，有利于该病害传播。",
            is_read=random.randint(0, 1),
            create_time=rnd_date(1, 30)
        ))
session.add_all(alerts)
session.commit()
print(f"  创建了 {len(alerts)} 条预警记录")

# ===== 6. 创建农药推荐记录 =====
print("创建农药推荐...")
# 农药记录已通过病害关联创建，此处不再额外创建

# ===== 7. 创建产量记录 =====
print("创建产量记录...")
yield_records = []
for u in normal_users:
    for _ in range(random.randint(3, 6)):
        crop = rnd(CROPS)
        exp = round(random.uniform(300, 1200), 1)
        act = round(exp * random.uniform(0.7, 1.15), 1)
        yield_records.append(YieldRecord(
            user_id=u.id,
            crop_name=crop,
            field_name=f"{crop}实验田{rnd(['1号', '2号', '3号', '东', '西'])}",
            area=rnd_decimal(1, 20),
            planted_area=rnd_decimal(0.8, 18),
            expected_yield=Decimal(str(exp)),
            actual_yield=Decimal(str(act)),
            yield_unit="kg/亩",
            record_date=rnd_date(10, 120),
            create_time=rnd_date(10, 120)
        ))
session.add_all(yield_records)
session.commit()
print(f"  创建了 {len(yield_records)} 条产量记录")

# ===== 8. 创建农事日历 =====
print("创建农事日历...")
calendars = []
for u in normal_users:
    for _ in range(random.randint(5, 10)):
        crop = rnd(CROPS)
        etype = rnd(EVENT_TYPES)
        title_map = {
            "播种": f"{crop}播种",
            "施肥": f"{crop}追肥（{rnd(['尿素', '复合肥', '有机肥', '钾肥'])}）",
            "灌溉": f"{crop}灌溉",
            "防治": f"{crop}病虫害防治打药",
            "收获": f"{crop}收获",
            "整地": f"{crop}田块整地",
            "排水": f"{crop}田块排水管理",
        }
        calendars.append(FarmCalendar(
            user_id=u.id,
            title=title_map[etype],
            content=f"{crop}的{etype}工作需要注意：{rnd(['选择晴天上午进行', '避开雨天和高温时段', '提前关注天气预报', '做好劳动保护措施'])}。",
            crop_name=crop,
            event_type=etype,
            event_date=rnd_date(-20, 90),
            is_done=random.randint(0, 1),
            is_public=1,
            create_time=rnd_date(20, 100)
        ))
session.add_all(calendars)
session.commit()
print(f"  创建了 {len(calendars)} 条农事日历记录")

# ===== 9. 创建地块信息 =====
print("创建地块信息...")
fields = []
for u in normal_users:
    for i in range(random.randint(2, 4)):
        crop = rnd(CROPS)
        fields.append(Field(
            user_id=u.id,
            field_name=f"{u.username}的{crop}基地{i+1}号",
            area=rnd_decimal(1, 50),
            location=f"浙江省{rnd(['杭州市', '宁波市', '温州市', '嘉兴市', '湖州市'])}{rnd(['余杭区', '萧山区', '临安区', '桐庐县', '建德市'])}",
            crop_name=crop,
            soil_type=rnd(SOIL_TYPES),
            description=f"该地块适宜种植{crop}，土壤{rnd(['肥沃', '排水良好', '酸碱适宜'])}，已连续种植{rnd(['2', '3', '4'])}年，建议轮作。",
            create_time=rnd_date(60, 200)
        ))
session.add_all(fields)
session.commit()
print(f"  创建了 {len(fields)} 条地块记录")

# ===== 10. 创建通知 =====
print("创建通知...")
notifications = []
for u in normal_users:
    for _ in range(random.randint(3, 7)):
        ntype = rnd(NOTIFY_TYPES)
        if ntype == "system":
            title = rnd(["系统更新通知", "账号安全提示", "功能升级公告", "数据备份完成"])
            content = rnd([
                "系统已完成例行维护，所有功能正常运行。",
                "您的账号已开通数据导出功能，可在个人中心使用。",
                "病虫害识别模型已更新至V2.1版本，识别准确率提升约5%。",
                "建议您定期修改密码，保护账号安全。",
            ])
        elif ntype == "warning":
            crop = rnd(CROPS)
            disease = rnd(CROP_DISEASES[crop])
            title = f"病害预警：{crop}发现{disease}"
            content = f"您的{crop}种植区域检测到{disease}风险，请及时检查并采取防治措施。近期天气条件有利于该病害传播。"
        else:
            title = rnd(["农事提醒", "施肥提醒", "收获提醒", "灌溉提醒"])
            content = f"您有一项{rnd(['施肥', '灌溉', '病虫害防治', '收获'])}任务待完成，请及时处理。"
        notifications.append(Notification(
            user_id=u.id,
            title=title,
            content=content,
            notify_type=ntype,
            is_read=random.randint(0, 1),
            create_time=rnd_date(1, 20)
        ))
session.add_all(notifications)
session.commit()
print(f"  创建了 {len(notifications)} 条通知记录")

# ===== 11. 创建收藏 =====
print("创建收藏...")
favorites = []
# 收藏病害
for u in normal_users:
    for _ in range(random.randint(2, 5)):
        fav_disease = rnd(diseases)
        favorites.append(Favorite(
            user_id=u.id,
            disease_id=fav_disease.id,
            record_id=None,
            create_time=rnd_date(5, 60)
        ))
# 收藏识别记录
for u in normal_users:
    for _ in range(random.randint(1, 3)):
        fav_record = rnd(records)
        favorites.append(Favorite(
            user_id=u.id,
            disease_id=None,
            record_id=fav_record.id,
            create_time=rnd_date(5, 60)
        ))
session.add_all(favorites)
session.commit()
print(f"  创建了 {len(favorites)} 条收藏记录")

# ===== 12. 创建反馈 =====
print("创建反馈...")
feedbacks = []
user_records = {u.id: [r for r in records if r.user_id == u.id] for u in normal_users}
for u in normal_users:
    recs = user_records[u.id]
    for _ in range(random.randint(2, 5)):
        rec = rnd(recs) if recs else rnd(records)
        # 随机找一个其他病害作为正确结果
        correct_disease = rnd(CROP_DISEASES[rec.crop_name])
        feedbacks.append(Feedback(
            record_id=rec.id,
            user_id=u.id,
            predicted_result=rec.disease_name,
            correct_result=correct_disease,
            feedback_content=rnd([
                "识别结果不准确，实际是" + correct_disease + "。",
                "判断基本正确，但病害程度应为" + rnd(["轻度", "中度"]) + "。",
                "结果正确，感谢系统的帮助！",
                "请更新该病害的图像数据以便提高识别准确率。",
                "识别结果有误，希望改进模型。",
            ]),
            status=rnd(["pending", "approved", "rejected"]),
            create_time=rnd_date(3, 45)
        ))
session.add_all(feedbacks)
session.commit()
print(f"  创建了 {len(feedbacks)} 条反馈记录")

# ===== 13. 创建操作日志 =====
print("创建操作日志...")
logs = []
all_records = records + pesticides + diseases
actions = [
    ("登录系统", "user", None),
    ("查看病害知识库", "disease", None),
    ("提交病虫害识别", "record", None),
    ("添加农药记录", "pesticide", None),
    ("修改个人信息", "user", None),
    ("查看数据统计", "record", None),
    ("添加地块信息", "field", None),
    ("创建农事日历", "calendar", None),
    ("提交用户反馈", "feedback", None),
    ("查看预警信息", "alert", None),
]
for u in normal_users:
    for _ in range(random.randint(8, 15)):
        action, target_type, target_id = rnd(actions)
        logs.append(OperationLog(
            user_id=u.id,
            action=action,
            target_type=target_type,
            target_id=target_id,
            description=f"用户 {u.username} {action}",
            ip_address=f"192.168.{random.randint(1, 10)}.{random.randint(1, 254)}",
            create_time=rnd_date(1, 50)
        ))
session.add_all(logs)
session.commit()
print(f"  创建了 {len(logs)} 条操作日志")

# ===== 汇总 =====
print("\n" + "=" * 50)
print("种子数据创建完成！汇总如下：")
print("=" * 50)
print(f"  用户:          {len(users)} 条")
print(f"  病害知识库:    {len(diseases)} 条")
print(f"  农药数据:      {len(pesticides)} 条")
print(f"  识别记录:      {len(records)} 条")
print(f"  预警信息:      {len(alerts)} 条")
print(f"  产量记录:      {len(yield_records)} 条")
print(f"  农事日历:      {len(calendars)} 条")
print(f"  地块信息:      {len(fields)} 条")
print(f"  通知消息:      {len(notifications)} 条")
print(f"  收藏记录:      {len(favorites)} 条")
print(f"  用户反馈:      {len(feedbacks)} 条")
print(f"  操作日志:      {len(logs)} 条")
print("=" * 50)
print("\n测试账号:")
print("  管理员: admin / admin123")
print("  普通用户: 张三 / 123456 或 李四 / 123456")

session.close()
