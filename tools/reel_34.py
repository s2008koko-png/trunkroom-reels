"""Reel 34: 大晦日・来年の目標「片付け」（捨てなくていい・使わないモノは預けて、新しい年をすっきりした部屋で）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
DEEP = (236, 120, 20)
SKY = (226, 240, 250)
GOLD = (250, 206, 110)
NIGHT = (30, 52, 92)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    # twinkling stars
    for i in range(26):
        x = (i * 193 + 80) % W
        y = 120 + (i * 331) % 1700
        r = 4 + (i % 3) * 2
        a = 0.5 + 0.5 * math.sin(t * 3 + i)
        c = tuple(int(NAVY[k] + (GOLD[k] - NAVY[k]) * a) for k in range(3))
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    text(img, "今年も、", 330, 120, WHITE, t, 0.0)
    text(img, "あと少し", 500, 170, ORANGE, t, 0.25)
    # calendar page
    p = prog(t, 0.6)
    if p > 0:
        o = int((1 - p) * 80)
        d.rounded_rectangle((300, 700 + o, 780, 1240 + o), radius=36, fill=WHITE)
        d.rounded_rectangle((300, 700 + o, 780, 840 + o), radius=36, fill=ORANGE)
        d.rectangle((300, 800 + o, 780, 840 + o), fill=ORANGE)
        for x in (400, 680):
            d.rounded_rectangle((x - 14, 660 + o, x + 14, 750 + o), radius=14, fill=GOLD)
        d.text((540, 772 + o), "12月", font=font(80), fill=WHITE, anchor="mm")
        d.text((540, 1030 + o), "31", font=font(300), fill=NAVY, anchor="mm")
    text(img, "来年の目標は？", 1400, 110, WHITE, t, 1.4)
    return img


def checkbox(d, x, y, s, on, q=1.0):
    d.rounded_rectangle((x, y, x + s, y + s), radius=12, fill=WHITE, outline=NAVY, width=7)
    if on:
        pts = [(x + s * 0.2, y + s * 0.52), (x + s * 0.43, y + s * 0.75), (x + s * 0.85, y + s * 0.18)]
        d.line(pts[:2], fill=ORANGE, width=14)
        if q > 0.5:
            d.line(pts[1:], fill=ORANGE, width=14)


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "毎年の目標", 330, 92, NAVY, t, 0.0)
    # notepad
    p = prog(t, 0.3)
    if p > 0:
        o = int((1 - p) * 70)
        d.rounded_rectangle((110, 470 + o, 970, 1060 + o), radius=40, fill=WHITE, outline=NAVY, width=10)
        d.rectangle((115, 475 + o, 965, 590 + o), fill=NAVY)
        d.text((540, 532 + o), "来年こそ！", font=font(66), fill=WHITE, anchor="mm")
        for i in range(7):
            xx = 190 + i * 117
            d.ellipse((xx - 16, 452 + o, xx + 16, 484 + o), fill=GOLD, outline=NAVY, width=5)
    q = prog(t, 0.8)
    if q > 0:
        checkbox(d, 170, 690, 110, False)
        text(img, "部屋を", 700, 100, NAVY, t, 0.8, cx=600)
        text(img, "片付ける", 880, 150, DEEP, t, 1.0, cx=540)
    text(img, "でも…", 1210, 90, GREY, t, 1.7)
    text(img, "捨てるのは大変", 1380, 116, NAVY, t, 1.95)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "捨てなくて", 320, 130, WHITE, t, 0.0)
    text(img, "大丈夫", 500, 170, NAVY, t, 0.25)
    # storage unit with door on the right, boxes sliding in from the left
    p = prog(t, 0.6)
    if p > 0:
        d.rounded_rectangle((600, 700, 990, 1240), radius=28, fill=NAVY)
        d.rounded_rectangle((640, 740, 950, 1240), radius=14, fill=NIGHT)
        for i in range(5):
            d.line((640, 790 + i * 90, 950, 790 + i * 90), fill=NAVY, width=8)
        d.ellipse((905, 1000, 935, 1030), fill=GOLD)
    d.line((60, 1244, 1020, 1244), fill=NAVY, width=10)
    for i, (w, h, st) in enumerate([(200, 180, 0.9), (170, 150, 1.25), (150, 130, 1.6)]):
        q = prog(t, st, 0.9)
        if q <= 0:
            continue
        x0 = 80 + i * 20
        x = x0 + q * (430 - i * 190 - x0 + 0)
        # each box travels toward the door and stops in a row
        tx = [390, 200, 60][i]
        x = -260 + q * (tx + 260)
        box(d, int(x), 1240 - h, w, h)
    text(img, "使わないモノは", 1370, 86, WHITE, t, 1.9)
    text(img, "預ける", 1485, 104, NAVY, t, 2.1)
    return img


def ico(d, kind, cx, cy):
    d.ellipse((cx - 78, cy - 78, cx + 78, cy + 78), fill=ORANGE)
    if kind == "air":
        for i in range(3):
            yy = cy - 30 + i * 30
            d.arc((cx - 52, yy - 17, cx - 4, yy + 17), 180, 360, fill=WHITE, width=9)
            d.arc((cx - 4, yy - 17, cx + 44, yy + 17), 0, 180, fill=WHITE, width=9)
    elif kind == "cam":
        d.rounded_rectangle((cx - 50, cy - 28, cx + 18, cy + 28), radius=8, fill=WHITE)
        d.polygon([(cx + 18, cy - 8), (cx + 52, cy - 28), (cx + 52, cy + 28), (cx + 18, cy + 8)], fill=WHITE)
    else:
        d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), outline=WHITE, width=9)
        d.line((cx, cy, cx, cy - 30), fill=WHITE, width=9)
        d.line((cx, cy, cx + 24, cy + 10), fill=WHITE, width=9)


def s4(t):
    img = Image.new("RGBA", (W, H), SKY + (255,))
    text(img, "預け先は", 320, 88, NAVY, t, 0.0)
    text(img, "安心の屋内型", 460, 120, DEEP, t, 0.25)
    rows = [("air", "冷暖房・除湿機", "完備の屋内型"), ("cam", "防犯カメラ・SECOM", "ICカードキー"),
            ("clock", "24時間365日", "出し入れ自由")]
    for i, (k, a, b) in enumerate(rows):
        q = prog(t, 0.7 + i * 0.4)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 640 + i * 290
        off = int((1 - q) * 120) * (1 if i % 2 == 0 else -1)
        dl.rounded_rectangle((70 + off, y, 1010 + off, y + 240), radius=120, fill=WHITE, outline=NAVY, width=8)
        ico(dl, k, 200 + off, y + 120)
        dl.text((320 + off, y + 84), a, font=font(66), fill=NAVY, anchor="lm")
        dl.text((320 + off, y + 168), b, font=font(52, False), fill=GREY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    # first sunrise of the year, rising at the bottom
    p = prog(t, 0.0, 1.6)
    cy = 2420 - int(260 * p)
    for i in range(12):
        ang = math.pi + math.pi * (i + 0.5) / 12
        x1, y1 = 540 + math.cos(ang) * 470, cy + math.sin(ang) * 470
        x2, y2 = 540 + math.cos(ang) * (560 + 30 * math.sin(t * 2 + i)), cy + math.sin(ang) * (560 + 30 * math.sin(t * 2 + i))
        d.line((x1, y1, x2, y2), fill=GOLD, width=14)
    d.ellipse((540 - 420, cy - 420, 540 + 420, cy + 420), fill=ORANGE)
    text(img, "新しい年を", 310, 96, WHITE, t, 0.0)
    text(img, "すっきりした部屋で", 450, 100, GOLD, t, 0.25)
    q = prog(t, 0.5)
    if q > 0:
        d.rounded_rectangle((70, 590, 1010, 960), radius=50, fill=CREAM)
    text(img, "DSトランクルーム", 700, 96, NAVY, t, 0.6)
    text(img, "代沢", 850, 130, DEEP, t, 0.75)
    text(img, "池ノ上駅から徒歩30秒", 1070, 76, WHITE, t, 1.0)
    pill(img, "24時間WEB内覧予約", 1230, 82, WHITE, NAVY, t, 1.3, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1390, 54, WHITE, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.8), (s3, 3.6), (s4, 3.8), (s5, 3.8)]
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
