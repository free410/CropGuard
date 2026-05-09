"""
将病害图片文件名从中文改为拼音，并更新数据库中的 image_url
"""
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.dirname(__file__))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.models.disease import Disease

# 中文到拼音映射
CROP_PINYIN = {
    "水稻": "shuidao",
    "小麦": "xiaomai",
    "玉米": "yumi",
    "番茄": "fanqie",
    "黄瓜": "huanggua",
    "辣椒": "lajiao",
    "茄子": "qiezi",
    "苹果": "pingguo",
    "葡萄": "putao",
    "柑橘": "ganju",
    "大豆": "dadou",
    "棉花": "mianhua",
}

DISEASE_PINYIN = {
    "稻瘟病": "daowenbing",
    "白叶枯病": "baiyekubing",
    "纹枯病": "wenkubing",
    "稻曲病": "daoqubing",
    "胡麻斑病": "humabanbing",
    "细菌性条斑病": "xijunxingtiaobanbing",
    "赤霉病": "chimeibing",
    "白粉病": "baifenbing",
    "锈病": "xiubing",
    "根腐病": "genfubing",
    "黑穗病": "heisuibing",
    "大斑病": "dabanbing",
    "小斑病": "xiaobanbing",
    "丝黑穗病": "siheisuibing",
    "茎腐病": "jingfubing",
    "早疫病": "zaoyibing",
    "晚疫病": "wanyibing",
    "灰霉病": "huimeibing",
    "叶霉病": "yemeibing",
    "病毒病": "bingdubing",
    "溃疡病": "kuiyangbing",
    "霜霉病": "shuangmeibing",
    "枯萎病": "kuweibing",
    "角斑病": "jiaobanbing",
    "疫病": "yibing",
    "炭疽病": "tanjubing",
    "青枯病": "qingkubing",
    "黄萎病": "huangweibing",
    "褐纹病": "hewenbing",
    "绵疫病": "mianyibing",
    "腐烂病": "fulanbing",
    "轮纹病": "lunwenbing",
    "斑点落叶病": "bandianluoyebing",
    "炭疽病": "tanjubing",
    "白腐病": "baifubing",
    "黑痘病": "heidoubing",
    "褐斑病": "heibanbing",
    "灰霉病": "huimeibing",
    "炭疽病": "tanjubing",
    "溃疡病": "kuiyangbing",
    "黄龙病": "huanglongbing",
    "炭疽病": "tanjubing",
    "疮痂病": "chuangjiabing",
    "树脂病": "shuzhibing",
    "煤污病": "meiwubing",
    "花叶病": "huayebing",
    "霜霉病": "shuangmeibing",
    "锈病": "xiubing",
    "根腐病": "genfubing",
    "菌核病": "jjunhebing",
    "孢囊线虫病": "baonangxianchongbing",
    "枯萎病": "kuweibing",
    "黄萎病": "huangweibing",
    "铃病": "lingbing",
    "褐斑病": "heibanbing",
    "红腐病": "hongfubing",
    "黑根腐病": "heigenfubing",
}

def safe_pinyin(name):
    """安全的拼音转换"""
    return DISEASE_PINYIN.get(name, name)

def rename_disease_images():
    disease_dir = os.path.join(settings.UPLOAD_DIR, "diseases")
    if not os.path.exists(disease_dir):
        print(f"目录不存在: {disease_dir}")
        return

    engine = create_engine(settings.DATABASE_URL, connect_args={"charset": "utf8mb4"})
    Session = sessionmaker(bind=engine)
    session = Session()

    renamed_count = 0
    db_updates = 0

    for filename in os.listdir(disease_dir):
        if not filename.endswith('.jpg'):
            continue

        # 解析中文文件名
        # 格式: 作物_病害.jpg
        if '_' not in filename:
            continue

        parts = filename[:-4].split('_', 1)  # 分成作物和病害
        if len(parts) != 2:
            continue

        old_crop, old_disease = parts
        new_crop = CROP_PINYIN.get(old_crop, old_crop)
        new_disease = safe_pinyin(old_disease)
        new_filename = f"{new_crop}_{new_disease}.jpg"

        old_path = os.path.join(disease_dir, filename)
        new_path = os.path.join(disease_dir, new_filename)

        if old_filename_exists := os.path.exists(new_path):
            # 新文件已存在（比如之前已经重命名过）
            pass
        else:
            os.rename(old_path, new_path)
            renamed_count += 1

        # 更新数据库
        disease = session.query(Disease).filter(
            Disease.crop_name == old_crop,
            Disease.disease_name == old_disease
        ).first()

        if disease:
            disease.image_url = f"/uploads/diseases/{new_filename}"
            db_updates += 1

    session.commit()
    session.close()

    print(f"重命名文件: {renamed_count}")
    print(f"更新数据库: {db_updates}")

    # 验证
    print("\n验证重命名后的文件:")
    engine2 = create_engine(settings.DATABASE_URL, connect_args={"charset": "utf8mb4"})
    Session2 = sessionmaker(bind=engine2)
    s2 = Session2()
    diseases = s2.query(Disease).limit(5).all()
    for d in diseases:
        url = d.image_url
        exists = os.path.exists(os.path.join(settings.UPLOAD_DIR, url.lstrip('/')))
        status = 'OK' if exists else 'MISSING'
        print(f"  {d.crop_name}_{d.disease_name}: {url} [{status}]")
    s2.close()

if __name__ == "__main__":
    rename_disease_images()
