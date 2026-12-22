"""Reel 25: 捨てる前に預ける考え方（捨てる・残すの二択じゃない／三つ目の選択「預ける」・迷ったらいったん預けてゆっくり決める）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)
DEEP = (236, 120, 20)


def qbox(img, cx, cy, s, ang):
    """A cardboard box with a question mark, tilted by ang degrees."""
    layer = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = s // 2, s // 2 + 20, s * 3 // 2, s * 3 // 2
    d.rounded_rectangle((x0, y0, x1, y1), radius=18, fill=BOX, outline=BOXD, width=8)
    d.polygon([(x0, y0), (x0 - 50, y0 - 70), (s - 10, y0 - 70), (s - 10, y0)], fill=(236, 206, 160), outline=BOXD)
    d.polygon([(x1, y0), (x1 + 50, y0 - 70), (s + 10, y0 - 70), (s + 10, y0)], fill=(236, 206, 160), outline=BOXD)
    d.text((s, (y0 + y1) // 2 + 6), "？", font=font(int(s * 0.62)), fill=NAVY, anchor="mm")
    layer = layer.rotate(ang, resample=Image.BICUBIC)
    img.alpha_composite(layer, (cx - s, cy - s))


def s1(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "捨てる？", 340, 150, WHITE, t, 0.0, cx=390)
    text(img, "残す？", 520, 150, NAVY, t, 0.35, cx=700)
    p = prog(t, 0.7, 0.4)
    if p > 0:
        d.ellipse((240, 1360, 840, 1440), fill=DEEP)
        ang = 9 * math.sin(t * 3.2) * p
        qbox(img, 540 + int(60 * math.sin(t * 3.2)), 1130 + int((1 - p) * 200), 330, ang)
    text(img, "迷うモノ、ありませんか", 760, 84, WHITE, t, 1.2)
    return img


def card(img, cx, cy, w, h, label, bg, fg, p, size=96, mark=None):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - p) * 80)
    d.rounded_rectangle((cx - w // 2, cy - h // 2 + off, cx + w // 2, cy + h // 2 + off), radius=44, fill=bg)
    if mark == "x":
        mx, my = cx, cy - 70 + off
        d.rounded_rectangle((mx - 60, my - 40, mx + 60, my + 80), radius=14, outline=fg, width=10)
        d.line((mx - 80, my - 40, mx + 80, my - 40), fill=fg, width=12)
        d.rectangle((mx - 26, my - 66, mx + 26, my - 40), fill=fg)
    elif mark == "home":
        mx, my = cx, cy - 60 + off
        d.polygon([(mx - 90, my), (mx, my - 80), (mx + 90, my)], fill=fg)
        d.rectangle((mx - 62, my, mx + 62, my + 84), fill=fg)
        d.rectangle((mx - 18, my + 30, mx + 18, my + 84), fill=bg)
    elif mark == "box":
        box(d, cx - 300, cy - 85 + off, 170, 170)
    ty = cy + (110 if mark in ("x", "home") else 0) + off
    tx = cx + (90 if mark == "box" else 0)
    d.text((tx, ty), label, font=font(size), fill=fg, anchor="mm")
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
    img.alpha_composite(layer)


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "二択じゃなくて", 340, 110, NAVY, t, 0.0)
    text(img, "大丈夫", 490, 130, NAVY, t, 0.2)
    p = prog(t, 0.5)
    if p > 0:
        card(img, 300, 830, 400, 380, "捨てる", WHITE, GREY, p, 84, "x")
    p = prog(t, 0.7)
    if p > 0:
        card(img, 780, 830, 400, 380, "残す", WHITE, GREY, p, 84, "home")
    p = prog(t, 1.5, 0.5)
    if p > 0:
        card(img, 540, 1270, 880, 300, "預ける", ORANGE, WHITE, p, 130, "box")
    pill(img, "三つ目の選択", 1080, 56, NAVY, WHITE, t, 1.4, padx=40, pady=20)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "迷ったら", 330, 110, WHITE, t, 0.0, black=False)
    text(img, "いったん預ける", 500, 130, ORANGE, t, 0.25)
    # calendar pages flipping past a resting box, then "ゆっくり決める"
    p = prog(t, 0.7, 0.4)
    if p > 0:
        box(d, 150, 960 + int((1 - p) * 120), 300, 260)
        d.rectangle((110, 1220, 490, 1236), fill=NAVY2)
    n = int(prog(t, 1.0, 1.4) * 3 + 0.001)
    for i in range(3):
        q = prog(t, 1.0 + i * 0.4, 0.35)
        if q <= 0:
            continue
        x, y = 570 + i * 46, 900 + i * 40 - int((1 - q) * 90)
        d.rounded_rectangle((x, y, x + 330, y + 330), radius=26, fill=CREAM, outline=NAVY2, width=6)
        d.rounded_rectangle((x, y, x + 330, y + 86), radius=26, fill=ORANGE)
        d.rectangle((x, y + 50, x + 330, y + 86), fill=ORANGE)
        for k in (80, 250):
            d.rounded_rectangle((x + k - 10, y - 24, x + k + 10, y + 30), radius=8, fill=WHITE)
        if i == 2:
            for r in range(3):
                for c in range(4):
                    cxx, cyy = x + 60 + c * 70, y + 140 + r * 64
                    d.ellipse((cxx - 14, cyy - 14, cxx + 14, cyy + 14), fill=SOFT if (r, c) != (2, 3) else ORANGE)
    text(img, "時間をおいて", 1350, 76, WHITE, t, 2.0, black=False)
    text(img, "ゆっくり決める", 1460, 100, WHITE, t, 2.2)
    return img


def glyph(d, kind, cx, cy):
    d.ellipse((cx - 74, cy - 74, cx + 74, cy + 74), fill=NAVY)
    if kind == "air":
        for i in range(3):
            yy = cy - 30 + i * 30
            d.arc((cx - 50, yy - 16, cx - 4, yy + 16), 180, 360, fill=WHITE, width=9)
            d.arc((cx - 4, yy - 16, cx + 42, yy + 16), 0, 180, fill=WHITE, width=9)
    elif kind == "cam":
        d.rounded_rectangle((cx - 46, cy - 26, cx + 16, cy + 26), radius=8, fill=WHITE)
        d.polygon([(cx + 16, cy - 6), (cx + 48, cy - 26), (cx + 48, cy + 26), (cx + 16, cy + 6)], fill=WHITE)
    elif kind == "shield":
        d.polygon([(cx - 38, cy - 34), (cx, cy - 48), (cx + 38, cy - 34), (cx + 38, cy + 6), (cx, cy + 48),
                   (cx - 38, cy + 6)], fill=WHITE)
    elif kind == "card":
        d.rounded_rectangle((cx - 46, cy - 30, cx + 46, cy + 30), radius=9, fill=WHITE)
        d.rectangle((cx - 46, cy - 14, cx + 46, cy - 1), fill=ORANGE)


def s4(t):
    img = Image.new("RGBA", (W, H), SOFT + (255,))
    text(img, "預けている間も", 330, 92, NAVY, t, 0.0, black=False)
    text(img, "安心の屋内型", 470, 124, NAVY, t, 0.2)
    tiles = [("air", "冷暖房・", "除湿機完備"), ("cam", "防犯カメラ", "24時間監視"),
             ("shield", "SECOM", "導入"), ("card", "ICカード", "キー")]
    for i, (k, a, b) in enumerate(tiles):
        q = prog(t, 0.5 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        x = 70 + (i % 2) * 480
        y = 640 + (i // 2) * 440 + int((1 - q) * 100)
        d.rounded_rectangle((x, y, x + 460, y + 410), radius=48, fill=WHITE)
        d.rounded_rectangle((x, y, x + 460, y + 24), radius=12, fill=ORANGE)
        glyph(d, k, x + 230, y + 130)
        d.text((x + 230, y + 260), a, font=font(62), fill=NAVY, anchor="mm")
        d.text((x + 230, y + 340), b, font=font(62 if k in ("air", "card") else 46, k in ("air", "card")),
               fill=NAVY if k in ("air", "card") else GREY, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "世田谷区代沢", 320, 60, SOFT, t, 0.0, black=False)
    text(img, "DSトランクルーム代沢", 450, 88, WHITE, t, 0.15)
    p = prog(t, 0.4, 0.4)
    if p > 0:
        d.rounded_rectangle((540 - int(400 * p), 540, 540 + int(400 * p), 552), radius=6, fill=ORANGE)
    text(img, "池ノ上駅から徒歩30秒", 670, 72, ORANGE, t, 0.5)
    p = prog(t, 0.8, 0.4)
    if p > 0:
        d.rounded_rectangle((70, 800, 1010, 800 + int(330 * p)), radius=56, fill=NAVY2)
    text(img, "24時間365日", 900, 104, WHITE, t, 0.9)
    text(img, "出し入れ自由", 1030, 104, WHITE, t, 1.05)
    pill(img, "24時間WEB内覧予約", 1290, 80, ORANGE, WHITE, t, 1.35, padx=48, pady=34)
    text(img, "まずは内覧から", 1460, 60, SOFT, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.6), (s3, 3.6), (s4, 4.0), (s5, 3.8)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        s = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
