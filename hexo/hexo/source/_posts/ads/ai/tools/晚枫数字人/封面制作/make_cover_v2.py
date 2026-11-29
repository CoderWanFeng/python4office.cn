# -*- coding: utf-8 -*-
"""晚枫数字人开源 · 公众号封面 2.35:1（4700x2000 -> 2350x1000）"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 4700, 2000
BG = (16, 15, 11)
CREAM = (247, 241, 227)
MUTED = (176, 168, 152)
LIME = (198, 242, 78)
RED = (255, 84, 58)
CARD = (250, 246, 234)
INK = (24, 22, 17)
FONT = "/Users/wanfeng/Library/Fonts/TencentSans-W7.ttf"
PHOTO = "/Users/wanfeng/晚枫工作室/工作室资料/个人照片/自然版正装证件照.jpg"
OUT = "/Users/wanfeng/晚枫工作室/code/个人网站/python4office.cn/hexo/hexo/source/_posts/ads/ai/tools/晚枫数字人/封面制作/cover-v2.jpg"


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

# 右侧青色冷光
glow = Image.new("L", (2000, 2000), 0)
gd = ImageDraw.Draw(glow)
gd.ellipse([300, 300, 1700, 1700], fill=40)
glow = glow.filter(ImageFilter.GaussianBlur(210))
green = Image.new("RGB", (2000, 2000), (58, 78, 26))
canvas.paste(green, (3300, -300), glow)

# 左侧暖光
glow2 = Image.new("L", (1600, 1600), 0)
gd2 = ImageDraw.Draw(glow2)
gd2.ellipse([350, 350, 1250, 1250], fill=26)
glow2 = glow2.filter(ImageFilter.GaussianBlur(200))
warm = Image.new("RGB", (1600, 1600), (70, 34, 22))
canvas.paste(warm, (-500, 500), glow2)

d = ImageDraw.Draw(canvas)

# ---------- 左侧文案 ----------
X = 250
# kicker
d.rectangle([X, 292, X + 12, 368], fill=LIME)
text_top(d, X + 42, 288, "程序员晚枫 · 晚枫数字人 Skill v2.2.0", f(74), MUTED)

# 第一行
y1 = 402
h1, _ = text_top(d, X, y1, "下载 ", f(168), CREAM)
w_before = tl(d, "下载 ", f(168))
text_top(d, X + w_before, y1, "5000", f(168), LIME)
w_num = tl(d, "5000", f(168))
text_top(d, X + w_before + w_num, y1, " 次后", f(168), CREAM)

# 主标题：自适应收字
y2 = y1 + h1 + 26
h2sz = 342
while tl(d, "我把数字人开源了", f(h2sz)) > 2620:
    h2sz -= 4
h2, w2 = text_top(d, X, y2, "我把数字人开源了", f(h2sz), CREAM)

# 副标题
y3 = y2 + h2 + 60
h3, _ = text_top(d, X, y3, "短片 4–10 秒 0 元，长片 30 秒起按秒付", f(96), MUTED)

# 徽标
y4 = y3 + h3 + 58
pf = f(56)
p1 = "GitHub · MIT 开源"
pw1 = tl(d, p1, pf)
d.rounded_rectangle([X, y4, X + pw1 + 76, y4 + 108], radius=54, fill=LIME)
text_top(d, X + 38, y4 + 22, p1, pf, INK)

p2 = "MiniMax H3 长视频"
pw2 = tl(d, p2, pf)
x2 = X + pw1 + 76 + 28
d.rounded_rectangle([x2, y4, x2 + pw2 + 76, y4 + 108], radius=54, outline=(96, 90, 76), width=4)
text_top(d, x2 + 38, y4 + 22, p2, pf, CREAM)

# 底部说明
y5 = 1650
d.line([X, y5 - 44, X + 2500, y5 - 44], fill=(52, 49, 40), width=3)
hf, _ = text_top(d, X, y5, "46 个文件，报价先跑、钱在后头", f(64), (140, 133, 119))
text_top(d, X + 2500 - 330, y5, "2026 · 11", f(56), (110, 104, 92))

# ---------- 右侧：手机视频卡 ----------
px, py, pw_card, ph_card = 3680, 240, 700, 1280
# 品牌色错位描边，垫在手机后面
bf = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bfd = ImageDraw.Draw(bf)
bfd.rounded_rectangle([px + 30, py + 36, px + pw_card + 30, py + ph_card + 36], radius=84,
                      outline=LIME + (120,), width=5)
canvas.paste(bf, (0, 0), bf)
# 阴影
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(sh)
sd.rounded_rectangle([px + 14, py + 30, px + pw_card + 14, py + ph_card + 30], radius=84, fill=(0, 0, 0, 155))
sh = sh.filter(ImageFilter.GaussianBlur(42))
canvas.paste(sh, (0, 0), sh)

# 照片裁切铺满
photo = Image.open(PHOTO).convert("RGB")
pw0, ph0 = photo.size
scale = max(pw_card / pw0, ph_card / ph0)
nw, nh = int(pw0 * scale + 0.5), int(ph0 * scale + 0.5)
face = photo.resize((nw, nh), Image.LANCZOS)
ox = (nw - pw_card) // 2
oy = 0
face = face.crop((ox, oy, ox + pw_card, oy + ph_card))
# 照片整体压一点暖调，避免纯白在深底上发刺
tint = Image.new("RGB", face.size, (250, 243, 228))
face = Image.blend(face, tint, 0.05)

card = Image.new("RGBA", (pw_card, ph_card), (0, 0, 0, 0))
card.paste(face, (0, 0))
overlay = Image.new("RGBA", (pw_card, ph_card), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
# 顶部压暗
for i in range(0, 220, 4):
    a = int(150 * (1 - i / 220) ** 1.4)
    od.rectangle([0, i, pw_card, i + 4], fill=(8, 8, 6, a))
# 底部压暗
for i in range(0, 640, 4):
    a = int(245 * (i / 640) ** 1.05)
    y = ph_card - 640 + i
    od.rectangle([0, y, pw_card, y + 4], fill=(8, 8, 6, a))
card = Image.alpha_composite(card, overlay)

cd = ImageDraw.Draw(card)
# REC
cd.ellipse([44, 48, 86, 90], fill=RED + (255,))
text_top(cd, 106, 46, "数字人 · 说话中", f(38), (255, 255, 255))
# 右上角分辨率
tag = "H3 · 768P"
tf = f(32)
tw = tl(cd, tag, tf)
cd.rounded_rectangle([pw_card - tw - 64, 44, pw_card - 34, 98], radius=27, fill=(0, 0, 0, 120))
text_top(cd, pw_card - tw - 49, 56, tag, tf, (226, 220, 206))

# 播放键
cd.ellipse([44, ph_card - 372, 168, ph_card - 248], fill=CREAM + (245,))
cd.polygon([(92, ph_card - 334), (92, ph_card - 286), (132, ph_card - 310)], fill=INK + (255,))
# 时间码
text_top(cd, 196, ph_card - 358, "00:10", f(64), CREAM)
sub_tc = "/ 03:00"
stf = f(40)
text_top(cd, 196 + tl(cd, "00:10", f(64)) + 16, ph_card - 334, sub_tc, stf, (170, 164, 150))

# 波形
rng = np.random.default_rng(7)
bx = 44
bw = 10
bgap = 12
base = ph_card - 150
for i in range(46):
    hgt = int(rng.integers(14, 92))
    if i % 9 in (0, 4):
        hgt += 28
    alpha = int(rng.integers(170, 245))
    cd.rounded_rectangle([bx, base - hgt, bx + bw, base], radius=5, fill=LIME + (alpha,))
    bx += bw + bgap

# 进度条
cd.rounded_rectangle([44, ph_card - 96, pw_card - 44, ph_card - 90], radius=3, fill=(255, 255, 255, 60))
cd.rounded_rectangle([44, ph_card - 96, 44 + int((pw_card - 88) * 0.22), ph_card - 90], radius=3, fill=LIME + (255,))
cap = "30 秒起，多长都行"
caf = f(40)
text_top(cd, 44, ph_card - 84, cap, caf, (204, 198, 184))
text_top(cd, pw_card - 44 - tl(cd, "按秒计费", caf), ph_card - 84, "按秒计费", caf, (204, 198, 184))

# 圆角蒙版
mask = Image.new("L", (pw_card, ph_card), 0)
md = ImageDraw.Draw(mask)
md.rounded_rectangle([0, 0, pw_card, ph_card], radius=78, fill=255)
card.putalpha(mask)
canvas.paste(card, (px, py), card)
# 外框
d.rounded_rectangle([px, py, px + pw_card, py + ph_card], radius=78, outline=(238, 232, 218), width=6)

# ---------- 中缝虚线 ----------
for yy in range(300, 1780, 52):
    d.rounded_rectangle([3436, yy, 3442, yy + 26], radius=3, fill=(56, 53, 44))

# ---------- 下载量贴纸（压在手机左上角） ----------
pill = "5000+ 次下载"
pff = f(64)
pwid = tl(d, pill, pff)
pcard = Image.new("RGBA", (int(pwid + 104), 168), (0, 0, 0, 0))
pdr = ImageDraw.Draw(pcard)
pdr.rounded_rectangle([4, 10, pwid + 96, 158], radius=74, fill=LIME + (255,))
text_top(pdr, 52, 32, pill, pff, INK)
pcard = pcard.rotate(-7, expand=True, resample=Image.BICUBIC)
psh = pcard.split()[3].point(lambda a: int(a * 0.55)).filter(ImageFilter.GaussianBlur(16))
shadow_layer = Image.new("RGBA", pcard.size, (0, 0, 0, 0))
shadow_layer.putalpha(psh)
canvas.paste(Image.new("RGB", pcard.size, (0, 0, 0)), (3418, 96), shadow_layer)
canvas.paste(pcard, (3410, 86), pcard)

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