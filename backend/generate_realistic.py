"""
生成逼真的农作物病害图片 - 使用 PIL 绘制
运行方式: python generate_realistic.py
"""
import sys
import os
import math
import random

sys.path.insert(0, os.path.dirname(__file__))

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops

# ===== 作物基础配置 =====
CROPS = {
    "水稻": {"leaf_color": (60, 130, 60), "bg_color": (240, 245, 235), "leaf_shape": "long"},
    "小麦": {"leaf_color": (80, 140, 50), "bg_color": (245, 240, 220), "leaf_shape": "narrow"},
    "玉米": {"leaf_color": (70, 135, 55), "bg_color": (235, 245, 225), "leaf_shape": "wide"},
    "番茄": {"leaf_color": (50, 140, 50), "bg_color": (230, 240, 220), "leaf_shape": "compound"},
    "黄瓜": {"leaf_color": (60, 145, 55), "bg_color": (235, 245, 225), "leaf_shape": "lobed"},
    "辣椒": {"leaf_color": (55, 135, 50), "bg_color": (230, 240, 220), "leaf_shape": "oval"},
    "茄子": {"leaf_color": (50, 110, 45), "bg_color": (225, 235, 215), "leaf_shape": "lobed"},
    "苹果": {"leaf_color": (45, 120, 45), "bg_color": (230, 240, 225), "leaf_shape": "oval"},
    "葡萄": {"leaf_color": (55, 125, 50), "bg_color": (235, 242, 228), "leaf_shape": "lobed"},
    "柑橘": {"leaf_color": (50, 130, 50), "bg_color": (230, 240, 220), "leaf_shape": "oval"},
    "大豆": {"leaf_color": (55, 120, 45), "bg_color": (235, 240, 220), "leaf_shape": "trifoliate"},
    "棉花": {"leaf_color": (60, 130, 50), "bg_color": (230, 240, 220), "leaf_shape": "lobed"},
}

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

# ===== 病害配置 =====
DISEASES = {
    "水稻": {
        "稻瘟病": {"spot_color": (80, 80, 50), "spot_type": "blight", "pattern": "scattered"},
        "白叶枯病": {"spot_color": (180, 160, 100), "spot_type": "blight", "pattern": "streak"},
        "纹枯病": {"spot_color": (100, 90, 70), "spot_type": "rot", "pattern": "patch"},
        "稻曲病": {"spot_color": (120, 140, 60), "spot_type": "fungal", "pattern": "cluster"},
        "胡麻斑病": {"spot_color": (70, 60, 40), "spot_type": "blight", "pattern": "scattered"},
        "细菌性条斑病": {"spot_color": (160, 140, 80), "spot_type": "blight", "pattern": "streak"},
    },
    "小麦": {
        "赤霉病": {"spot_color": (180, 60, 60), "spot_type": "fungal", "pattern": "cluster"},
        "白粉病": {"spot_color": (220, 220, 200), "spot_type": "powdery", "pattern": "spread"},
        "锈病": {"spot_color": (180, 100, 40), "spot_type": "rust", "pattern": "scattered"},
        "纹枯病": {"spot_color": (100, 90, 70), "spot_type": "rot", "pattern": "patch"},
        "根腐病": {"spot_color": (80, 60, 40), "spot_type": "rot", "pattern": "spread"},
        "黑穗病": {"spot_color": (40, 30, 20), "spot_type": "fungal", "pattern": "cluster"},
    },
    "玉米": {
        "大斑病": {"spot_color": (100, 80, 50), "spot_type": "blight", "pattern": "streak"},
        "小斑病": {"spot_color": (90, 75, 50), "spot_type": "blight", "pattern": "scattered"},
        "锈病": {"spot_color": (160, 90, 40), "spot_type": "rust", "pattern": "scattered"},
        "纹枯病": {"spot_color": (100, 90, 60), "spot_type": "rot", "pattern": "patch"},
        "丝黑穗病": {"spot_color": (30, 25, 20), "spot_type": "fungal", "pattern": "cluster"},
        "茎腐病": {"spot_color": (70, 55, 35), "spot_type": "rot", "pattern": "spread"},
    },
    "番茄": {
        "早疫病": {"spot_color": (100, 70, 40), "spot_type": "blight", "pattern": "target"},
        "晚疫病": {"spot_color": (60, 80, 50), "spot_type": "blight", "pattern": "spread"},
        "灰霉病": {"spot_color": (120, 120, 110), "spot_type": "fungal", "pattern": "spread"},
        "叶霉病": {"spot_color": (160, 130, 60), "spot_type": "fungal", "pattern": "patch"},
        "病毒病": {"spot_color": (200, 200, 80), "spot_type": "viral", "pattern": "mosaic"},
        "溃疡病": {"spot_color": (130, 100, 60), "spot_type": "bacterial", "pattern": "scattered"},
    },
    "黄瓜": {
        "霜霉病": {"spot_color": (80, 120, 80), "spot_type": "downy", "pattern": "spread"},
        "白粉病": {"spot_color": (230, 225, 200), "spot_type": "powdery", "pattern": "spread"},
        "灰霉病": {"spot_color": (130, 125, 110), "spot_type": "fungal", "pattern": "patch"},
        "枯萎病": {"spot_color": (60, 50, 30), "spot_type": "wilt", "pattern": "spread"},
        "病毒病": {"spot_color": (210, 205, 80), "spot_type": "viral", "pattern": "mosaic"},
        "角斑病": {"spot_color": (140, 120, 80), "spot_type": "bacterial", "pattern": "scattered"},
    },
    "辣椒": {
        "疫病": {"spot_color": (70, 85, 55), "spot_type": "blight", "pattern": "spread"},
        "病毒病": {"spot_color": (200, 195, 70), "spot_type": "viral", "pattern": "mosaic"},
        "炭疽病": {"spot_color": (130, 50, 40), "spot_type": "fungal", "pattern": "scattered"},
        "灰霉病": {"spot_color": (115, 110, 100), "spot_type": "fungal", "pattern": "patch"},
        "白粉病": {"spot_color": (225, 220, 195), "spot_type": "powdery", "pattern": "spread"},
        "青枯病": {"spot_color": (50, 45, 30), "spot_type": "wilt", "pattern": "spread"},
    },
    "茄子": {
        "黄萎病": {"spot_color": (160, 150, 80), "spot_type": "wilt", "pattern": "spread"},
        "枯萎病": {"spot_color": (65, 55, 35), "spot_type": "wilt", "pattern": "spread"},
        "褐纹病": {"spot_color": (110, 75, 50), "spot_type": "blight", "pattern": "streak"},
        "灰霉病": {"spot_color": (125, 118, 105), "spot_type": "fungal", "pattern": "patch"},
        "绵疫病": {"spot_color": (80, 95, 70), "spot_type": "fungal", "pattern": "soft"},
        "病毒病": {"spot_color": (195, 190, 75), "spot_type": "viral", "pattern": "mosaic"},
    },
    "苹果": {
        "腐烂病": {"spot_color": (60, 40, 30), "spot_type": "canker", "pattern": "patch"},
        "轮纹病": {"spot_color": (110, 90, 60), "spot_type": "fungal", "pattern": "target"},
        "斑点落叶病": {"spot_color": (100, 70, 50), "spot_type": "blight", "pattern": "scattered"},
        "锈病": {"spot_color": (170, 100, 50), "spot_type": "rust", "pattern": "scattered"},
        "炭疽病": {"spot_color": (135, 55, 45), "spot_type": "fungal", "pattern": "scattered"},
        "白粉病": {"spot_color": (228, 222, 195), "spot_type": "powdery", "pattern": "spread"},
    },
    "葡萄": {
        "霜霉病": {"spot_color": (85, 125, 85), "spot_type": "downy", "pattern": "spread"},
        "白腐病": {"spot_color": (200, 195, 170), "spot_type": "fungal", "pattern": "patch"},
        "黑痘病": {"spot_color": (40, 35, 30), "spot_type": "fungal", "pattern": "scattered"},
        "褐斑病": {"spot_color": (120, 85, 60), "spot_type": "blight", "pattern": "scattered"},
        "灰霉病": {"spot_color": (130, 122, 110), "spot_type": "fungal", "pattern": "patch"},
        "炭疽病": {"spot_color": (140, 60, 50), "spot_type": "fungal", "pattern": "scattered"},
    },
    "柑橘": {
        "溃疡病": {"spot_color": (150, 130, 70), "spot_type": "bacterial", "pattern": "raised"},
        "黄龙病": {"spot_color": (200, 190, 60), "spot_type": "viral", "pattern": "mosaic"},
        "炭疽病": {"spot_color": (130, 55, 40), "spot_type": "fungal", "pattern": "scattered"},
        "疮痂病": {"spot_color": (140, 115, 65), "spot_type": "fungal", "pattern": "scattered"},
        "树脂病": {"spot_color": (100, 80, 50), "spot_type": "fungal", "pattern": "patch"},
        "煤污病": {"spot_color": (60, 55, 50), "spot_type": "fungal", "pattern": "spread"},
    },
    "大豆": {
        "花叶病": {"spot_color": (210, 205, 90), "spot_type": "viral", "pattern": "mosaic"},
        "霜霉病": {"spot_color": (75, 115, 75), "spot_type": "downy", "pattern": "spread"},
        "锈病": {"spot_color": (165, 95, 45), "spot_type": "rust", "pattern": "scattered"},
        "根腐病": {"spot_color": (70, 55, 35), "spot_type": "rot", "pattern": "spread"},
        "菌核病": {"spot_color": (190, 185, 160), "spot_type": "fungal", "pattern": "cluster"},
        "孢囊线虫病": {"spot_color": (90, 80, 55), "spot_type": "nematode", "pattern": "scattered"},
    },
    "棉花": {
        "枯萎病": {"spot_color": (55, 45, 30), "spot_type": "wilt", "pattern": "spread"},
        "黄萎病": {"spot_color": (170, 160, 85), "spot_type": "wilt", "pattern": "spread"},
        "铃病": {"spot_color": (80, 70, 55), "spot_type": "fungal", "pattern": "patch"},
        "褐斑病": {"spot_color": (115, 80, 55), "spot_type": "blight", "pattern": "scattered"},
        "红腐病": {"spot_color": (160, 60, 50), "spot_type": "fungal", "pattern": "patch"},
        "黑根腐病": {"spot_color": (45, 35, 25), "spot_type": "rot", "pattern": "spread"},
    },
}


def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def get_font(size=20):
    """获取系统可用字体"""
    font_paths = [
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simsun.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/seguiemj.ttf",
    ]
    for fp in font_paths:
        if os.path.exists(fp):
            try:
                from PIL import ImageFont
                return ImageFont.truetype(fp, size)
            except:
                pass
    from PIL import ImageFont
    return ImageFont.load_default()


def draw_leaf_base(draw, w, h, crop_cfg, shape):
    """绘制叶片基础形状"""
    lc = crop_cfg["leaf_color"]
    cx, cy = w // 2, h // 2

    if shape == "long":
        # 水稻叶片 - 长条形
        for i in range(5):
            offset = (i - 2) * 8
            draw.ellipse([cx - 80 + offset, cy - 130, cx + 80 + offset, cy + 130],
                         fill=lc, outline=(max(0, lc[0]-20), max(0, lc[1]-20), max(0, lc[2]-20)))
    elif shape == "narrow":
        # 小麦叶片 - 细长
        for i in range(5):
            offset = (i - 2) * 10
            draw.ellipse([cx - 50 + offset, cy - 135, cx + 60 + offset, cy + 135],
                         fill=lc, outline=(max(0, lc[0]-15), max(0, lc[1]-15), max(0, lc[2]-15)))
    elif shape == "wide":
        # 玉米叶片 - 宽长
        for i in range(4):
            offset = (i - 1.5) * 15
            draw.ellipse([cx - 90 + offset, cy - 130, cx + 100 + offset, cy + 130],
                         fill=lc, outline=(max(0, lc[0]-15), max(0, lc[1]-15), max(0, lc[2]-15)))
    elif shape == "compound":
        # 番茄叶片 - 复叶
        draw.ellipse([cx - 140, cy - 120, cx + 140, cy + 120], fill=lc)
        for i in range(7):
            angle = -math.pi / 2 + (i - 3) * 0.4
            ex = int(cx + 130 * math.cos(angle))
            ey = int(cy + 130 * math.sin(angle))
            draw.line([cx, cy, ex, ey], fill=lc, width=18)
            draw.ellipse([ex - 55, ey - 35, ex + 55, ey + 35],
                         fill=lc, outline=(max(0, lc[0]-20), max(0, lc[1]-20), max(0, lc[2]-20)))
    elif shape == "lobed":
        # 黄瓜/葡萄/茄子叶片 - 掌状裂叶
        draw.ellipse([cx - 130, cy - 110, cx + 130, cy + 110], fill=lc)
        for i in range(5):
            angle = -math.pi / 2 + (i - 2) * 0.6
            ex = int(cx + 130 * math.cos(angle))
            ey = int(cy + 130 * math.sin(angle))
            draw.line([cx, cy, ex, ey], fill=lc, width=14)
            draw.ellipse([ex - 50, ey - 35, ex + 50, ey + 35],
                         fill=lc, outline=(max(0, lc[0]-18), max(0, lc[1]-18), max(0, lc[2]-18)))
    elif shape == "oval":
        # 苹果/柑橘/辣椒叶片 - 椭圆形
        draw.ellipse([cx - 120, cy - 100, cx + 120, cy + 100], fill=lc)
        draw.ellipse([cx - 110, cy - 90, cx + 110, cy + 90],
                     fill=lc, outline=(max(0, lc[0]-15), max(0, lc[1]-15), max(0, lc[2]-15)))
    elif shape == "trifoliate":
        # 大豆叶片 - 三出复叶
        draw.ellipse([cx - 130, cy - 110, cx + 130, cy + 110], fill=lc)
        for i in range(3):
            angle = -math.pi / 2 + (i - 1) * 1.0
            ex = int(cx + 120 * math.cos(angle))
            ey = int(cy + 120 * math.sin(angle))
            draw.line([cx, cy, ex, ey], fill=lc, width=12)
            draw.ellipse([ex - 60, ey - 40, ex + 60, ey + 40],
                         fill=lc, outline=(max(0, lc[0]-18), max(0, lc[1]-18), max(0, lc[2]-18)))
    else:
        draw.ellipse([cx - 130, cy - 110, cx + 130, cy + 110], fill=lc)


def add_veins(draw, w, h, crop_cfg):
    """添加叶脉纹理"""
    lc = crop_cfg["leaf_color"]
    vein_color = (max(0, lc[0]-25), max(0, lc[1]-25), max(0, lc[2]-15))
    cx, cy = w // 2, h // 2

    # 主脉
    draw.line([cx, cy - 100, cx, cy + 100], fill=vein_color, width=4)
    # 侧脉
    for i in range(5):
        y = cy - 80 + i * 40
        draw.line([cx, y, cx - 80, y - 30], fill=vein_color, width=2)
        draw.line([cx, y, cx + 80, y - 30], fill=vein_color, width=2)


def add_disease_spots(img, crop_name, disease_name, disease_cfg, severity="中度"):
    """添加病斑"""
    draw = ImageDraw.Draw(img)
    w, h = img.size
    cx, cy = w // 2, h // 2
    spot_c = disease_cfg["spot_color"]
    pattern = disease_cfg["pattern"]
    spot_type = disease_cfg["spot_type"]

    # 病斑数量根据严重程度
    if severity == "重度":
        num_spots = random.randint(12, 20)
        max_size = random.randint(40, 70)
    elif severity == "中度":
        num_spots = random.randint(6, 12)
        max_size = random.randint(25, 45)
    else:
        num_spots = random.randint(3, 8)
        max_size = random.randint(15, 30)

    for _ in range(num_spots):
        size = random.randint(8, max_size)

        if pattern == "scattered":
            x = random.randint(40, w - 40)
            y = random.randint(40, h - 40)
        elif pattern == "streak":
            x = cx + random.randint(-80, 80)
            y = random.randint(30, h - 30)
        elif pattern == "patch":
            x = cx + random.randint(-60, 60)
            y = cy + random.randint(-60, 60)
        elif pattern == "cluster":
            x = cx + random.randint(-40, 40)
            y = cy + random.randint(-40, 40)
        elif pattern == "spread":
            x = random.randint(20, w - 20)
            y = random.randint(20, h - 20)
        elif pattern == "mosaic":
            x = random.randint(30, w - 30)
            y = random.randint(30, h - 30)
            size = random.randint(5, min(15, max_size))
        elif pattern == "raised":
            x = random.randint(40, w - 40)
            y = random.randint(40, h - 40)
        elif pattern == "soft":
            x = cx + random.randint(-50, 50)
            y = cy + random.randint(-50, 50)
        else:
            x = random.randint(30, w - 30)
            y = random.randint(30, h - 30)

        # 绘制病斑 - 各种类型
        if spot_type == "rust":
            # 锈病 - 圆形凸起
            for r in range(size, max(4, size - 12), -1):
                c = tuple(min(255, max(0, spot_c[i] + (size - r) * 2)) for i in range(3))
                draw.ellipse([x - r, y - r, x + r, y + r], fill=c)
        elif spot_type == "powdery":
            # 白粉病 - 粉末状
            for _ in range(5):
                dx = random.randint(-size // 2, size // 2)
                dy = random.randint(-size // 2, size // 2)
                r = max(2, random.randint(2, max(3, size // 3)))
                draw.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=spot_c)
        elif spot_type == "blight":
            # 疫病 - 同心圆靶斑
            step = max(2, size // 6)
            for r in range(size, max(4, size - 14), -step):
                shade = tuple(min(255, max(0, spot_c[i] - (size - r) * 3)) for i in range(3))
                draw.ellipse([x - r, y - r, x + r, y + r], fill=shade)
        elif spot_type == "downy":
            # 霜霉病 - 霉层
            for _ in range(8):
                dx = random.randint(-size // 2, size // 2)
                dy = random.randint(-size // 2, size // 2)
                r = max(2, random.randint(2, max(3, size // 2)))
                draw.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=spot_c)
        elif spot_type == "fungal":
            # 真菌病斑 - 斑点群
            for _ in range(random.randint(3, 6)):
                dx = random.randint(-size // 2, size // 2)
                dy = random.randint(-size // 2, size // 2)
                r = max(2, random.randint(2, max(3, size // 2)))
                draw.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=spot_c)
        elif spot_type == "viral":
            # 病毒病 - 花叶
            for _ in range(random.randint(4, 8)):
                dx = random.randint(-size // 2, size // 2)
                dy = random.randint(-size // 2, size // 2)
                r = max(2, random.randint(2, max(3, size // 2)))
                draw.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=spot_c)
        elif spot_type == "bacterial":
            # 细菌病斑 - 水渍状
            draw.ellipse([x - size, y - size // 2, x + size, y + size // 2], fill=spot_c)
        elif spot_type == "canker":
            # 腐烂病 - 凹陷腐烂
            for r in range(size, max(6, size - 8), -2):
                c = tuple(max(0, spot_c[i] - (size - r) * 4) for i in range(3))
                draw.ellipse([x - r, y - r, x + r, y + r], fill=c)
        elif spot_type == "wilt":
            # 枯萎病 - 褐色干枯
            draw.line([x - size, y, x + size, y], fill=spot_c, width=random.randint(3, 8))
        elif spot_type == "rot":
            # 腐烂 - 软腐状
            step = max(2, size // 4)
            for r in range(size, max(5, size - 10), -step):
                c = tuple(max(0, spot_c[i] - (size - r) * 5) for i in range(3))
                draw.ellipse([x - r, y - r, x + r, y + r], fill=c)
        elif spot_type == "nematode":
            # 线虫病
            draw.ellipse([x - size, y - size, x + size, y + size], fill=spot_c)
        else:
            draw.ellipse([x - size, y - size, x + size, y + size], fill=spot_c)

    return img


def add_noise_and_texture(img, crop_cfg):
    """添加纹理和噪点"""
    pixels = img.load()
    w, h = img.size
    lc = crop_cfg["leaf_color"]

    # 随机噪点
    for _ in range(w * h // 25):
        px = random.randint(0, w - 1)
        py = random.randint(0, h - 1)
        p = pixels[px, py]
        delta = random.randint(-12, 12)
        if isinstance(p, tuple) and len(p) >= 3:
            pixels[px, py] = (
                max(0, min(255, p[0] + delta)),
                max(0, min(255, p[1] + delta)),
                max(0, min(255, p[2] + delta)),
            )

    return img


def create_realistic_disease_image(crop_name, disease_name, size=(400, 300), filename=None):
    """生成逼真的病害图片"""
    w, h = size
    crop_cfg = CROPS.get(crop_name, {"leaf_color": (60, 130, 60), "bg_color": (240, 245, 235), "leaf_shape": "oval"})
    disease_cfg = DISEASES.get(crop_name, {}).get(disease_name,
        {"spot_color": (100, 80, 50), "spot_type": "fungal", "pattern": "scattered"})

    # 创建基础图片
    bg = crop_cfg["bg_color"]
    img = Image.new("RGB", (w, h), bg)
    draw = ImageDraw.Draw(img)

    # 绘制叶片
    draw_leaf_base(draw, w, h, crop_cfg, crop_cfg["leaf_shape"])

    # 添加叶脉
    add_veins(draw, w, h, crop_cfg)

    # 应用滤镜增加叶片质感
    img = img.filter(ImageFilter.SMOOTH_MORE)
    img = img.filter(ImageFilter.GaussianBlur(radius=1))

    # 添加病斑
    severity = random.choice(["轻度", "中度", "重度"])
    img = add_disease_spots(img, crop_name, disease_name, disease_cfg, severity)

    # 添加噪点和纹理
    img = add_noise_and_texture(img, crop_cfg)

    # 颜色调整 - 增加饱和度
    enhancer = ImageEnhance.Color(img)
    img = enhancer.enhance(1.15)

    # 增加对比度
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.08)

    # 添加轻微暗角效果
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    vdraw = ImageDraw.Draw(overlay)
    for i in range(30, 0, -1):
        alpha = int(20 * (1 - i / 30))
        vdraw.rectangle([i, i, w - i, h - i], outline=(0, 0, 0, alpha))
    img_rgba = img.convert("RGBA")
    img_rgba = ImageChops.blend(img_rgba, overlay, 0.3)
    img = img_rgba.convert("RGB")

    if filename:
        img.save(filename, "JPEG", quality=92)
    return img


def create_realistic_record_image(crop_name, disease_name, confidence, severity, size=(400, 300), filename=None):
    """生成逼真的识别记录图片"""
    crop_cfg = CROPS.get(crop_name, {"leaf_color": (60, 130, 60), "bg_color": (240, 245, 235), "leaf_shape": "oval"})
    disease_cfg = DISEASES.get(crop_name, {}).get(disease_name,
        {"spot_color": (100, 80, 50), "spot_type": "fungal", "pattern": "scattered"})

    w, h = size
    img = create_realistic_disease_image(crop_name, disease_name, size, None)
    draw = ImageDraw.Draw(img)

    # 添加严重程度色带
    if severity == "重度":
        stripe_color = (200, 40, 30)
    elif severity == "中度":
        stripe_color = (220, 150, 10)
    else:
        stripe_color = (20, 160, 80)

    draw.rectangle([0, 0, w, 5], fill=stripe_color)
    draw.rectangle([0, h - 5, w, h], fill=stripe_color)

    # 添加作物标签
    label_x, label_y = 10, 10
    draw.rounded_rectangle([label_x, label_y, label_x + 80, label_y + 26], radius=13, fill=(255, 255, 255, 200))

    # 添加标签文字
    font_small = get_font(12)
    draw.text((label_x + 40, label_y + 13), crop_name, fill=(50, 50, 50), font=font_small, anchor="mm")

    if filename:
        img.save(filename, "JPEG", quality=92)
    return img


def main():
    # 设置工作目录为 backend 目录
    import pathlib
    backend_dir = pathlib.Path(__file__).parent.absolute()
    import os
    os.chdir(backend_dir)

    from app.core.config import settings

    disease_dir = os.path.join(settings.UPLOAD_DIR, "diseases")
    record_dir = os.path.join(settings.UPLOAD_DIR, "records")
    os.makedirs(disease_dir, exist_ok=True)
    os.makedirs(record_dir, exist_ok=True)
    print(f"图片保存目录: {settings.UPLOAD_DIR} (完整路径: {os.path.abspath(settings.UPLOAD_DIR)})")

    # 生成病害图片
    print("生成病害图片...")
    for crop, diseases in DISEASES.items():
        for disease, cfg in diseases.items():
            filename = f"{CROP_PINYIN.get(crop, crop)}_{to_pinyin(disease)}.jpg"
            filepath = os.path.join(disease_dir, filename)
            if not os.path.exists(filepath):
                create_realistic_disease_image(crop, disease, size=(400, 300), filename=filepath)
                print(f"  [生成] {crop} - {disease}")
            else:
                print(f"  [跳过] {crop} - {disease} (已存在)")

    print(f"\n病害图片生成完成: {disease_dir}")

    # 生成识别记录图片
    print("\n生成识别记录图片...")
    record_count = 0
    import random as rnd
    for i in range(120):
        crop = rnd.choice(list(DISEASES.keys()))
        disease = rnd.choice(list(DISEASES[crop].keys()))
        conf = round(rnd.uniform(65.0, 99.5), 1)
        sev = "重度" if conf >= 88 else ("中度" if conf >= 75 else "轻度")
        filename = f"{i}.jpg"
        filepath = os.path.join(record_dir, filename)
        if not os.path.exists(filepath):
            create_realistic_record_image(crop, disease, conf, sev, size=(400, 300), filename=filepath)
        record_count += 1

    print(f"识别记录图片生成完成: {record_count}张")
    print("\n全部完成!")


if __name__ == "__main__":
    main()
