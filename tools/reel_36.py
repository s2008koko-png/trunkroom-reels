"""Reel 36: 初売り・福袋（買いすぎて部屋がいっぱい・今は使わないモノは預けて新しいモノの場所をつくる）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SKY = (226, 240, 250)
GOLD = (250, 206, 110)
RED = (214, 64, 48)
GREEN = (60, 140, 90)
BLUE = (60, 90, 140)


def bag(d, x, y, w, h, col, mark=None):
    """simple paper shopping bag with rope handles"""
    d.arc((x + w * 0.22, y - h * 0.28, x + w * 0.78, y + h * 0.22), 180, 360, fill=NAVY, width=9)
    d.rounded_rectangle((x, y, x + w, y + h), radius=12, fill=col, outline=WHITE, width=7)
    d.rectangle((x, y, x + w, y + int(h * 0.14)), fill=WHITE)
    if mark:
        r = int(w * 0.27)
        cx, cy = x + w // 2, y + int(h * 0.58)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE)
        d.text((cx, cy - 4), mark, font=font(int(r * 1.25)), fill=col, anchor="mm")


def s1(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 1560, W, H), fill=NAVY)
    pill(img, "新春・初売りシーズン", 330, 62, NAVY, WHITE, t, 0.0)
    text(img, "初売りで", 520, 160, WHITE, t, 0.2)
    text(img, "買いすぎて", 710, 160, NAVY, t, 0.45)
    text(img, "ませんか？", 900, 160, WHITE, t, 0.7)
    spec = [(90, 1230, 250, 330, RED, "福", 1.0), (390, 1180, 290, 380, BLUE, None, 1.2),
            (730, 1260, 250, 300, GREEN, None, 1.4)]
    for x, y, w, h, col, mk, st in spec:
        p = prog(t, st)
        if p > 0:
            bag(d, x, y + int((1 - p) * 500), w, h, col, mk)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "新しいモノが増えて", 330, 100, NAVY, t, 0.0)
    text(img, "部屋がいっぱい", 480, 132, RED, t, 0.25)
    # room outline (house shape) filling with bags and boxes
    d.polygon([(140, 820), (540, 620), (940, 820)], fill=NAVY)
    d.rectangle((180, 820, 900, 1430), fill=WHITE, outline=NAVY, width=12)
    items = [("box", 210, 1230, 210, 190), ("bag", 440, 1200, 180, 220, RED), ("box", 650, 1240, 230, 180),
             ("bag", 230, 1010, 170, 210, BLUE), ("box", 430, 1000, 200, 190), ("bag", 670, 1020, 180, 210, GREEN),
             ("box", 300, 850, 190, 150), ("box", 560, 850, 200, 150)]
    for i, it in enumerate(items):
        p = prog(t, 0.6 + i * 0.22, 0.35)
        if p <= 0:
            continue
        o = int((1 - p) * 500)
        if it[0] == "box":
            box(d, it[1], it[2] - o, it[3], it[4])
        else:
            bag(d, it[1], it[2] - o + 10, it[3], it[4] - 10, it[5])
    text(img, "置き場所がない…", 1480, 64, GREY, t, 2.4, black=False)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "今は使わないモノは", 330, 96, WHITE, t, 0.0)
    text(img, "預ける", 530, 220, ORANGE, t, 0.25)
    # left: home, right: storage locker, boxes travel along dotted line
    p = prog(t, 0.6)
    if p > 0:
        d.polygon([(90, 1010), (250, 900), (410, 1010)], fill=CREAM)
        d.rectangle((120, 1010, 380, 1230), fill=CREAM)
        d.rectangle((215, 1090, 285, 1230), fill=ORANGE)
        d.rounded_rectangle((690, 880, 990, 1230), radius=18, fill=ORANGE)
        for c in range(2):
            d.rounded_rectangle((716 + c * 132, 910, 832 + c * 132, 1204), radius=8, fill=CREAM)
            d.ellipse((810 - c * 84, 1046, 826 - c * 84, 1062), fill=NAVY)
        for i in range(6):
            cx = 440 + i * 44
            d.ellipse((cx - 9, 1261, cx + 9, 1279), fill=WHITE)
    q = ((t - 1.1) % 1.6) / 1.6 if t > 1.1 else -1
    if q >= 0:
        x = int(400 + q * 250)
        box(d, x - 60, 1120 - int(math.sin(q * math.pi) * 90), 120, 100)
    text(img, "家", 1310, 60, WHITE, t, 0.8, black=False, cx=250)
    text(img, "トランクルーム", 1310, 52, WHITE, t, 0.8, black=False, cx=840)
    text(img, "新しいモノの場所ができる", 1450, 70, GOLD, t, 1.9)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), SKY + (255,))
    text(img, "使いたいときは", 320, 90, NAVY, t, 0.0)
    text(img, "すぐ取り出せる", 450, 118, ORANGE, t, 0.2)
    rows = [("24時間365日", "出し入れ自由"), ("池ノ上駅から", "徒歩30秒"), ("冷暖房・除湿機", "完備の屋内型")]
    for i, (a, b) in enumerate(rows):
        q = prog(t, 0.7 + i * 0.4)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 640 + i * 290
        o = int((1 - q) * 140) * (1 if i % 2 else -1)
        dl.rounded_rectangle((70 + o, y, 1010 + o, y + 240), radius=120, fill=WHITE)
        dl.ellipse((96 + o, y + 26, 284 + o, y + 214), fill=NAVY)
        dl.text((190 + o, y + 114), str(i + 1), font=font(110), fill=ORANGE, anchor="mm")
        dl.text((330 + o, y + 82), a, font=font(78), fill=NAVY, anchor="lm")
        dl.text((330 + o, y + 170), b, font=font(58, False), fill=GREY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 200), fill=ORANGE)
    d.rectangle((0, 1620, W, H), fill=ORANGE)
    text(img, "新しい年は", 340, 84, WHITE, t, 0.0, black=False)
    text(img, "すっきりした部屋で", 460, 100, WHITE, t, 0.15)
    q = prog(t, 0.4)
    if q > 0:
        d.rounded_rectangle((70, 620, 1010, 1010), radius=50, fill=CREAM)
        d.rounded_rectangle((70, 980, 1010, 1010), radius=14, fill=ORANGE)
    text(img, "DSトランクルーム", 740, 100, NAVY, t, 0.5)
    text(img, "代沢", 880, 140, ORANGE, t, 0.65)
    text(img, "世田谷区代沢・池ノ上駅すぐ", 1120, 64, WHITE, t, 0.95, black=False)
    pill(img, "24時間WEB内覧予約", 1280, 82, ORANGE, WHITE, t, 1.25, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1440, 56, WHITE, t, 1.55, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.6), (s3, 3.6), (s4, 3.8), (s5, 3.8)]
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
