"""Reel 12: 24時間365日出し入れ自由（早朝でも・深夜でも・休日でも、駅から徒歩30秒）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
MID = (40, 62, 100)
SKY = (190, 225, 240)
YEL = (255, 205, 90)


def clock(d, cx, cy, r, ang_h, ang_m, ring=NAVY, face=WHITE, hand=NAVY):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ring)
    r2 = int(r * 0.86)
    d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), fill=face)
    for k in range(12):
        a = math.radians(k * 30)
        r0 = r2 * (0.80 if k % 3 == 0 else 0.87)
        d.line((cx + r0 * math.sin(a), cy - r0 * math.cos(a), cx + r2 * 0.94 * math.sin(a), cy - r2 * 0.94 * math.cos(a)),
               fill=ring, width=max(4, r // 22))
    for ang, ln, w, col in [(ang_h, 0.48, r // 11, hand), (ang_m, 0.72, r // 16, ORANGE)]:
        a = math.radians(ang)
        d.line((cx, cy, cx + r2 * ln * math.sin(a), cy - r2 * ln * math.cos(a)), fill=col, width=max(6, w))
    d.ellipse((cx - r // 12, cy - r // 12, cx + r // 12, cy + r // 12), fill=hand)


def sun(d, cx, cy, r, col=ORANGE, rays=True):
    if rays:
        for k in range(8):
            a = math.radians(k * 45)
            d.line((cx + r * 1.3 * math.cos(a), cy + r * 1.3 * math.sin(a), cx + r * 1.75 * math.cos(a), cy + r * 1.75 * math.sin(a)),
                   fill=col, width=max(6, int(r * 0.2)))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)


def moon(d, cx, cy, r, col, bg):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    o = int(r * 0.45)
    d.ellipse((cx - r + o, cy - r - o // 2, cx + r + o, cy + r - o // 2), fill=bg)


def star(d, cx, cy, r, col):
    if r < 3:
        return
    k = r * 0.25
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k),
               (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], fill=col)


def s1(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "荷物を取り出せる時間、", 360, 78, NAVY, t, 0.0, black=False)
    text(img, "気にして", 520, 140, NAVY, t, 0.25)
    text(img, "いませんか？", 700, 140, ORANGE, t, 0.5)
    p = prog(t, 0.6, 0.5)
    if p > 0:
        r = int(270 * p)
        m = t * 300
        clock(d, 540, 1150, r, 300 + m / 12, m)
    # question bubbles
    for k, (x, y) in enumerate([(170, 960), (910, 1010)]):
        q = prog(t, 1.4 + k * 0.3, 0.35)
        if q > 0:
            rr = int(70 * q)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=ORANGE)
            if q > 0.9:
                d.text((x, y), "?", font=font(96), fill=WHITE, anchor="mm")
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "24時間", 440, 250, ORANGE, t, 0.0)
    text(img, "365日", 720, 220, WHITE, t, 0.3)
    pill(img, "出し入れ自由", 960, 104, ORANGE, WHITE, t, 0.7, padx=60, pady=34)
    # ring of 24 dots lighting up around a box
    cx, cy, r = 540, 1310, 170
    p = prog(t, 1.1, 1.4)
    lit = int(24 * p)
    for k in range(24):
        a = math.radians(k * 15)
        x, y = cx + r * math.sin(a), cy - r * math.cos(a)
        col = YEL if k < lit else MID
        d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=col)
    box(d, cx - 80, cy - 70, 160, 140)
    return img


def card(img, t, st, y, h, bg, draw):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * 140)
    d.rounded_rectangle((70 - off, y, 1010 - off, y + h), radius=48, fill=bg)
    draw(d, 70 - off, y)
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    text(img, "いつでも、あなたの都合で", 340, 76, WHITE, t, 0.0)

    def row(icon, a, b):
        def f(d, x, y):
            cx, cy = x + 170, y + 150
            d.ellipse((cx - 105, cy - 105, cx + 105, cy + 105), fill=NAVY)
            icon(d, cx, cy)
            d.text((x + 330, y + 115), a, font=font(104), fill=NAVY, anchor="lm")
            d.text((x + 334, y + 222), b, font=font(50, False), fill=GREY, anchor="lm")
        return f

    def i_sun(d, cx, cy):
        d.line((cx - 70, cy + 34, cx + 70, cy + 34), fill=CREAM, width=10)
        d.pieslice((cx - 48, cy - 14, cx + 48, cy + 82), 180, 360, fill=YEL)
        for k in range(5):
            a = math.radians(200 + k * 35)
            d.line((cx + 62 * math.cos(a), cy + 34 + 62 * math.sin(a), cx + 84 * math.cos(a), cy + 34 + 84 * math.sin(a)), fill=YEL, width=9)

    def i_moon(d, cx, cy):
        moon(d, cx - 8, cy + 4, 56, YEL, NAVY)
        star(d, cx + 52, cy - 46, 22, CREAM)

    def i_cal(d, cx, cy):
        d.rounded_rectangle((cx - 58, cy - 50, cx + 58, cy + 62), radius=12, fill=CREAM)
        d.rounded_rectangle((cx - 58, cy - 50, cx + 58, cy - 14), radius=12, fill=ORANGE)
        d.rectangle((cx - 58, cy - 26, cx + 58, cy - 14), fill=ORANGE)
        for dx in (-30, 30):
            d.rounded_rectangle((cx + dx - 7, cy - 68, cx + dx + 7, cy - 34), radius=6, fill=CREAM)
        for r_ in range(2):
            for c in range(3):
                x0, y0 = cx - 40 + c * 30, cy + r_ * 30
                d.rectangle((x0, y0, x0 + 18, y0 + 18), fill=ORANGE if (r_, c) == (1, 2) else NAVY)

    card(img, t, 0.4, 470, 300, WHITE, row(i_sun, "早朝でも", "出かける前に、サッと"))
    card(img, t, 0.9, 810, 300, WHITE, row(i_moon, "深夜でも", "仕事帰りに、ゆっくり"))
    card(img, t, 1.4, 1150, 300, WHITE, row(i_cal, "休日でも", "使いたい日に、すぐ"))
    return img


def tile(img, t, st, x, y, w, h, bg, draw):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * 80)
    d.rounded_rectangle((x, y + off, x + w, y + h + off), radius=44, fill=bg)
    draw(d, x, y + off)
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "通いやすくて、安心", 340, 98, NAVY, t, 0.0)

    def big(d, x, y):
        cx, cy = x + 150, y + 190
        d.polygon([(cx, cy + 95), (cx - 62, cy), (cx + 62, cy)], fill=ORANGE)
        d.ellipse((cx - 70, cy - 90, cx + 70, cy + 50), fill=ORANGE)
        d.ellipse((cx - 26, cy - 46, cx + 26, cy + 6), fill=NAVY)
        d.text((x + 280, y + 110), "池ノ上駅から", font=font(64, False), fill=CREAM, anchor="lm")
        d.text((x + 276, y + 250), "徒歩30秒", font=font(140), fill=ORANGE, anchor="lm")

    def a(d, x, y):
        cx, cy = x + 225, y + 120
        d.rounded_rectangle((cx - 86, cy - 56, cx + 86, cy + 56), radius=16, fill=NAVY)
        d.rectangle((cx - 86, cy - 28, cx + 86, cy - 4), fill=ORANGE)
        d.rectangle((cx - 62, cy + 18, cx - 10, cy + 36), fill=CREAM)
        d.text((x + 225, y + 270), "ICカードキー", font=font(62), fill=NAVY, anchor="mm")
        d.text((x + 225, y + 360), "で入室", font=font(52, False), fill=GREY, anchor="mm")

    def b(d, x, y):
        cx, cy = x + 225, y + 120
        d.rounded_rectangle((cx - 90, cy - 44, cx + 30, cy + 44), radius=12, fill=NAVY)
        d.polygon([(cx + 30, cy - 12), (cx + 92, cy - 46), (cx + 92, cy + 46), (cx + 30, cy + 12)], fill=NAVY)
        d.ellipse((cx - 66, cy - 22, cx - 34, cy + 10), fill=ORANGE)
        d.text((x + 225, y + 270), "防犯カメラ", font=font(66), fill=NAVY, anchor="mm")
        d.text((x + 225, y + 360), "24時間監視", font=font(52, False), fill=GREY, anchor="mm")

    tile(img, t, 0.4, 70, 470, 940, 400, NAVY, big)
    tile(img, t, 1.3, 70, 930, 450, 460, WHITE, a)
    tile(img, t, 1.7, 560, 930, 450, 460, WHITE, b)
    text(img, "SECOM導入", 1460, 60, ORANGE, t, 2.3)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    # sun -> dotted arc -> moon
    q = prog(t, 0.0, 0.5)
    if q > 0:
        sun(d, 230, 520, int(62 * q), ORANGE)
        moon(d, 850, 520, int(78 * q), YEL, NAVY)
    n = int(9 * prog(t, 0.3, 0.8))
    for k in range(n):
        a = math.radians(180 + 22.5 * k)
        d.ellipse((540 + 190 * math.cos(a) - 11, 520 + 160 * math.sin(a) - 11, 540 + 190 * math.cos(a) + 11, 520 + 160 * math.sin(a) + 11), fill=CREAM)
    for k, (sx, sy) in enumerate([(680, 330), (960, 380)]):
        star(d, sx, sy, int(26 * prog(t, 0.6 + k * 0.2, 0.3)), CREAM)
    text(img, "いつでも、取り出せる。", 760, 84, WHITE, t, 0.3)
    p = prog(t, 0.6)
    if p > 0:
        d.rounded_rectangle((80, 890, 1000, 1500), radius=60, fill=CREAM)
    text(img, "まずは内覧から", 1000, 88, NAVY, t, 0.7)
    pill(img, "24時間WEB内覧予約", 1180, 72, ORANGE, WHITE, t, 0.9, padx=40)
    text(img, "DSトランクルーム代沢", 1380, 78, NAVY, t, 1.15)
    return img


M.SCENES = [(s1, 3.2), (s2, 3.4), (s3, 3.8), (s4, 4.4), (s5, 3.8)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        ims += [s2(1.6).convert("RGB").resize((360, 640)), s3(1.1).convert("RGB").resize((360, 640))]
        s = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
