"""
生成占位图图片，用于填充系统中的图片展示。
运行方式: python generate_images.py
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from PIL import Image, ImageDraw, ImageFont
import random

# 所有作物及其颜色配置
CROP_COLORS = {
    "水稻": {"bg": (76, 175, 80), "accent": (255, 235, 59)},    # 绿色
    "小麦": {"bg": (255, 193, 7), "accent": (121, 85, 72)},      # 黄色
    "玉米": {"bg": (255, 193, 7), "accent": (255, 152, 0)},       # 橙黄
    "番茄": {"bg": (244, 67, 54), "accent": (255, 255, 255)},    # 红色
    "黄瓜": {"bg": (76, 175, 80), "accent": (139, 195, 74)},     # 深绿
    "辣椒": {"bg": (244, 67, 54), "accent": (255, 87, 34)},      # 红色
    "茄子": {"bg": (106, 27, 154), "accent": (206, 147, 216)},  # 紫色
    "苹果": {"bg": (244, 67, 54), "accent": (76, 175, 80)},      # 红绿
    "葡萄": {"bg": (156, 39, 176), "accent": (255, 255, 255)},  # 紫色
    "柑橘": {"bg": (255, 152, 0), "accent": (255, 235, 59)},    # 橙色
    "大豆": {"bg": (139, 195, 74), "accent": (255, 245, 157)},   # 浅绿
    "棉花": {"bg": (255, 255, 255), "accent": (189, 189, 189)},# 白色
}

# 所有作物
CROPS = ["水稻", "小麦", "玉米", "番茄", "黄瓜", "辣椒", "茄子", "苹果", "葡萄", "柑橘", "大豆", "棉花"]

def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

# 字体大小适配
def get_font(size=20):
    """获取系统可用字体"""
    font_paths = [
        "C:/Windows/Fonts/msyh.ttc",     # 微软雅黑
        "C:/Windows/Fonts/simhei.ttf",    # 黑体
        "C:/Windows/Fonts/simsun.ttc",    # 宋体
        "C:/Windows/Fonts/Arial.ttf",
    ]
    for fp in font_paths:
        if os.path.exists(fp):
            try:
                return ImageFont.truetype(fp, size)
            except:
                pass
    return ImageFont.load_default()

def draw_leaf(draw, cx, cy, size, color):
    """绘制简化叶片形状"""
    import math
    for i in range(3):
        angle = -math.pi/6 + i * math.pi/3
        ex = cx + int(size * 0.7 * math.cos(angle))
        ey = cy + int(size * 0.7 * math.sin(angle))
        draw.ellipse([ex-6, ey-6, ex+6, ey+6], fill=color)

def draw_circle(draw, cx, cy, r, color, outline_color=None):
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color, outline=outline_color or color)

def create_disease_image(crop_name, disease_name, size=(400, 300), filename=None):
    """为病害生成一张占位图"""
    w, h = size
    cfg = CROP_COLORS.get(crop_name, {"bg": (76, 175, 80), "accent": (255, 255, 255)})
    bg = cfg["bg"]
    accent = cfg["accent"]

    img = Image.new("RGB", (w, h), bg)
    draw = ImageDraw.Draw(img)

    # 绘制背景装饰 - 圆形
    for i, (x, y, r, alpha) in enumerate([
        (w*0.8, h*0.15, 80, 30),
        (w*0.1, h*0.75, 60, 20),
        (w*0.6, h*0.8, 50, 15),
        (w*0.85, h*0.6, 40, 10),
    ]):
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        # 用半透明圆
        for inner_r in range(r, r-15, -1):
            alpha_val = int(alpha * (1 - (r - inner_r) / 15))
            od.ellipse([x-inner_r, y-inner_r, x+inner_r, y+inner_r],
                      fill=(*accent[:3], max(0, min(255, alpha_val))))
        img.paste(overlay, mask=overlay.split()[3])

    # 画叶片装饰
    leaf_font = get_font(28)
    try:
        draw.text((w//2, h//3), "🌿", fill=accent, font=leaf_font, anchor="mm")
    except:
        pass

    # 作物标签背景
    label_w, label_h = 120, 32
    label_x = (w - label_w) // 2
    label_y = h - 60
    draw.rounded_rectangle([label_x, label_y, label_x+label_w, label_y+label_h],
                           radius=16, fill=(255, 255, 255, 180))

    # 作物名
    crop_font = get_font(16)
    draw.text((w//2, label_y + 8), crop_name, fill=(60, 60, 60), font=crop_font, anchor="mm")

    # 病害名
    disease_font = get_font(18)
    draw.text((w//2, label_y + label_h + 24), disease_name, fill=(255, 255, 255), font=disease_font, anchor="mm")

    # 加轻微纹理（噪点）
    pixels = img.load()
    for _ in range(w * h // 40):
        import random
        px = random.randint(0, w-1)
        py = random.randint(0, h-1)
        p = pixels[px, py]
        # 轻微变亮或变暗
        delta = random.randint(-8, 8)
        pixels[px, py] = (
            max(0, min(255, p[0] + delta)),
            max(0, min(255, p[1] + delta)),
            max(0, min(255, p[2] + delta)),
        )

    if filename:
        img.save(filename, "JPEG", quality=85)
    return img

def create_record_image(crop_name, disease_name, confidence, severity, size=(400, 300), filename=None):
    """为识别记录生成一张占位图"""
    w, h = size
    cfg = CROP_COLORS.get(crop_name, {"bg": (76, 175, 80), "accent": (255, 255, 255)})
    bg = cfg["bg"]
    accent = cfg["accent"]

    img = Image.new("RGB", (w, h), bg)
    draw = ImageDraw.Draw(img)

    # 背景圆形装饰
    for cx, cy, r in [(w//2, h//2, 120), (w*0.15, h*0.8, 40), (w*0.85, h*0.2, 50)]:
        overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        od.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(*[min(255, c+40) for c in bg[:3]], 60))
        img.paste(overlay, mask=overlay.split()[3])

    # 严重程度色带
    if severity == "重度":
        stripe_color = (220, 38, 38)
    elif severity == "中度":
        stripe_color = (245, 158, 11)
    else:
        stripe_color = (16, 185, 129)

    draw.rectangle([0, 0, w, 6], fill=stripe_color)
    draw.rectangle([0, h-6, w, h], fill=stripe_color)

    # 作物标签
    crop_font = get_font(15)
    label_x, label_y = 14, 14
    draw.rounded_rectangle([label_x, label_y, label_x+90, label_y+28], radius=14, fill=(255, 255, 255, 200))
    draw.text((label_x+45, label_y+14), crop_name, fill=(60, 60, 60), font=crop_font, anchor="mm")

    # 病害名（大字）
    disease_font = get_font(22)
    draw.text((w//2, h//2 - 10), disease_name, fill=(255, 255, 255), font=disease_font, anchor="mm")

    # 置信度
    conf_font = get_font(18)
    conf_text = f"置信度: {confidence}%"
    draw.text((w//2, h//2 + 28), conf_text, fill=(255, 255, 200), font=conf_font, anchor="mm")

    # 严重程度
    sev_font = get_font(14)
    sev_color = (255, 255, 255) if severity == "轻度" else (255, 200, 100)
    draw.text((w//2, h - 35), f"严重程度: {severity}", fill=sev_color, font=sev_font, anchor="mm")

    # 加轻微纹理
    pixels = img.load()
    import random
    for _ in range(w * h // 30):
        px = random.randint(0, w-1)
        py = random.randint(0, h-1)
        p = pixels[px, py]
        delta = random.randint(-6, 6)
        pixels[px, py] = (
            max(0, min(255, p[0] + delta)),
            max(0, min(255, p[1] + delta)),
            max(0, min(255, p[2] + delta)),
        )

    if filename:
        img.save(filename, "JPEG", quality=85)
    return img


def main():
    from app.core.config import settings

    disease_dir = os.path.join(settings.UPLOAD_DIR, "diseases")
    record_dir = os.path.join(settings.UPLOAD_DIR, "records")
    os.makedirs(disease_dir, exist_ok=True)
    os.makedirs(record_dir, exist_ok=True)
    print(f"图片将保存到: {settings.UPLOAD_DIR}")

    # 生成病害占位图 (72张)
    print("生成病害图片...")
    for crop in CROPS:
        diseases = {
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
        for disease in diseases.get(crop, []):
            safe_crop = crop
            safe_disease = disease.replace("/", "_").replace("\\", "_")
            filename = f"{safe_crop}_{safe_disease}.jpg"
            filepath = os.path.join(disease_dir, filename)
            if not os.path.exists(filepath):
                create_disease_image(crop, disease, size=(400, 300), filename=filepath)
    print(f"  病害图片生成完成: {disease_dir}")

    # 生成识别记录占位图 (最多113张)
    print("生成识别记录图片...")
    record_count = 0
    import random as rnd
    for i in range(120):  # 预留一些余量
        crop = rnd.choice(CROPS)
        diseases = {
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
        disease = rnd.choice(diseases[crop])
        conf = round(rnd.uniform(65.0, 99.5), 1)
        sev = "重度" if conf >= 88 else ("中度" if conf >= 75 else "轻度")

        filename = f"{i}.jpg"
        filepath = os.path.join(record_dir, filename)
        if not os.path.exists(filepath):
            create_record_image(crop, disease, conf, sev, size=(400, 300), filename=filepath)
        record_count += 1
    print(f"  识别记录图片生成完成: {record_count}张")

    print("\n图片生成全部完成!")
    print(f"  病害图片目录: {disease_dir}")
    print(f"  记录图片目录: {record_dir}")

if __name__ == "__main__":
    main()
