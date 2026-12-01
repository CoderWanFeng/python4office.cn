# -*- coding: utf-8 -*-
"""11 月复盘 · 公众号封面 2.35:1（4700x2000 -> 2350x1000）"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 4700, 2000
BG = (16, 15, 11)
CREAM = (247, 241, 227)
MUTED = (176, 168, 152)
LIME = (198, 242, 78)
BAR_LIME = (168, 216, 44)
RED = (192, 52, 42)
CARD = (250, 246, 234)
INK = (24, 22, 17)
CMUTED = (138, 130, 116)
TRACK = (228, 220, 202)
FONT = "/Users/wanfeng/Library/Fonts/TencentSans-W7.ttf"
OUT = "/Users/wanfeng/晚枫工作室/code/个人网站/python4office.cn/hexo/hexo/source/_posts/ads/ai/封面制作/cover-review-v2.jpg"


def f(sz):
    return ImageFont.truetype(FONT, sz)


def text_top(d, x, y, text, font, fill):
    bb = d.textbbox((0, 0), text, font=font)
    d.text((x - bb[0], y - bb[1]), text, font=font, fill=fill)
    return bb[3] - bb[1], bb[2] - bb[0]


def tl(d, text, font):
    return d.textlength(text, font=font)


# ---------- 背景 ----------
canvas = Image.new("RGB", (W, H), BG)
dots = Image.new("RGB", (W, H), BG)
dd = ImageDraw.Draw(dots)
for gy in range(70, H, 56):
    for gx in range(70, W, 56):
        dd.ellipse([gx, gy, gx + 5, gy + 5], fill=(31, 29, 23))
canvas = Image.blend(canvas, dots, 0.5)

glow = Image.new("L", (2000, 2000), 0)
gd = ImageDraw.Draw(glow)
gd.ellipse([300, 300, 1700, 1700], fill=38)
glow = glow.filter(ImageFilter.GaussianBlur(215))
green = Image.new("RGB", (2000, 2000), (58, 78, 26))
canvas.paste(green, (3350, -350), glow)

glow2 = Image.new("L", (1600, 1600), 0)
gd2 = ImageDraw.Draw(glow2)
gd2.ellipse([350, 350, 1250, 1250], fill=24)
glow2 = glow2.filter(ImageFilter.GaussianBlur(200))
warm = Image.new("RGB", (1600, 1600), (70, 34, 22))
canvas.paste(warm, (-500, 520), glow2)

d = ImageDraw.Draw(canvas)

# ---------- 左侧文案 ----------
X = 250
d.rectangle([X, 292, X + 12, 368], fill=LIME)
text_top(d, X + 42, 288, "程序员晚枫 · 11 月复盘", f(74), MUTED)

y1 = 396
h1, _ = text_top(d, X, y1, "11 月 33 篇文章", f(150), CREAM)

y2 = y1 + h1 + 40
h2sz = 300
while tl(d, "最火的居然是数字人", f(h2sz)) > 2560:
    h2sz -= 4
h2, w2 = text_top(d, X, y2, "最火的居然是数字人", f(h2sz), CREAM)

y3 = y2 + h2 + 56
h3, _ = text_top(d, X, y3, "我以为 Pro 版才是诚意之作", f(94), MUTED)

y4 = y3 + h3 + 56
pf = f(56)
p1 = "5545 次下载"
pw1 = tl(d, p1, pf)
d.rounded_rectangle([X, y4, X + pw1 + 76, y4 + 108], radius=54, fill=LIME)
text_top(d, X + 38, y4 + 22, p1, pf, INK)

p2 = "占下载总量 78%"
pw2 = tl(d, p2, pf)
x2 = X + pw1 + 76 + 28
d.rounded_rectangle([x2, y4, x2 + pw2 + 76, y4 + 108], radius=54, outline=(96, 90, 76), width=4)
text_top(d, x2 + 38, y4 + 22, p2, pf, CREAM)

y5 = 1650
d.line([X, y5 - 44, X + 2500, y5 - 44], fill=(52, 49, 40), width=3)
text_top(d, X, y5, "仓库 20 个 Skill，11 月新做 13 个", f(64), (140, 133, 119))
text_top(d, X + 2500 - 470, y5, "数据截至 2026-12-01", f(48), (110, 104, 92))

# ---------- 右侧：下载榜卡片 ----------
cw, ch = 1180, 1250
cx, cy = 3230, 330
PAD = 70
CONTENT = cw - PAD * 2

card = Image.new("RGBA", (cw, ch), CARD + (255,))
cd = ImageDraw.Draw(card)
# 顶部色条
cd.rounded_rectangle([0, 0, cw, 16], radius=8, fill=BAR_LIME + (255,))
# 标题
text_top(cd, PAD, 62, "11 月 Skill 下载榜", f(56), INK)
text_top(cd, PAD, 146, "SkillHub 公开数据", f(30), CMUTED)

rows = [
    ("晚枫数字人", "5545", 1.0, False),
    ("晚枫自动剪视频", "635", 635 / 5545, False),
    ("晚枫开源管家", "173", 173 / 5545, False),
]
name_f, val_f, note_f = f(46), f(78), f(32)
ry = 228
for name, val, ratio, is_pro in rows:
    text_top(cd, PAD, ry, name, name_f, INK)
    text_top(cd, cw - PAD - tl(cd, val, val_f), ry - 20, val, val_f, INK)
    bar_y = ry + 96
    cd.rounded_rectangle([PAD, bar_y, cw - PAD, bar_y + 18], radius=9, fill=TRACK + (255,))
    bwid = max(18, int(CONTENT * ratio))
    cd.rounded_rectangle([PAD, bar_y, PAD + bwid, bar_y + 18], radius=9, fill=BAR_LIME + (255,))
    ry += 200

# 分隔线
cd.line([PAD, ry + 6, cw - PAD, ry + 6], fill=(216, 208, 190), width=3)
ry += 46

# Pro 行（反差点）
text_top(cd, PAD, ry, "晚枫数字人 Pro", name_f, INK)
text_top(cd, cw - PAD - tl(cd, "100", val_f), ry - 20, "100", val_f, RED)
bar_y = ry + 96
cd.rounded_rectangle([PAD, bar_y, cw - PAD, bar_y + 18], radius=9, fill=TRACK + (255,))
cd.rounded_rectangle([PAD, bar_y, PAD + 26, bar_y + 18], radius=9, fill=RED + (255,))
text_top(cd, PAD, bar_y + 46, "投入差不多，下载差 55 倍", note_f, RED)

# 脚注
text_top(cd, PAD, ch - 96, "能取到下载量的 11 个 Skill，合计 7083 次", f(30), CMUTED)

# 圆角 + 旋转 + 阴影
mask = Image.new("L", (cw, ch), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw, ch], radius=36, fill=255)
card.putalpha(mask)
rot = card.rotate(-2.5, expand=True, resample=Image.BICUBIC)
sh = Image.new("RGBA", (rot.size[0] + 200, rot.size[1] + 200), (0, 0, 0, 0))
sh.paste(Image.new("RGBA", rot.size, (0, 0, 0, 150)), (100, 110), rot.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(34))
canvas.paste(sh, (cx - 100 + 12, cy - 100 + 18), sh)
canvas.paste(rot, (cx - (rot.size[0] - cw) // 2, cy - (rot.size[1] - ch) // 2), rot)

# ---------- 纹理与暗角 ----------
arr = np.asarray(canvas).astype(np.float32)
rng2 = np.random.default_rng(11)
arr = np.clip(arr + rng2.normal(0, 3.0, (H, W, 1)), 0, 255)
canvas = Image.fromarray(arr.astype(np.uint8))

vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-W * 0.25, -H * 0.45, W * 1.25, H * 1.45], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(260))
dark = Image.new("RGB", (W, H), (7, 6, 4))
canvas = Image.composite(canvas, dark, vig.point(lambda v: 90 + int(v * 0.65)))

out = canvas.resize((2350, 1000), Image.LANCZOS)
out.save(OUT, quality=94, subsampling=0, optimize=True)
print("saved", OUT)