"""Reel 35: 元日・思い出の品（お正月に見返すアルバムや子どもの作品・増えるけど捨てられない・思い出は預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
DEEP = (236, 120, 20)
SKY = (226, 240, 250)
GOLD = (250, 206, 110)
RED = (214, 64, 48)
GREEN = (60, 140, 90)


def s1(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    # slow drifting gold dots
    for i in range(18):
        x = (i * 241 + 60) % W
        y = (200 + i * 397 + int(t * 40)) % 1900
        r = 8 + (i % 3) * 5
        d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD)
    pill(img, "2027年 元日", 320, 66, NAVY, WHITE, t, 0.0)
    text(img, "あけまして", 520, 150, NAVY, t, 0.2)
    text(img, "おめでとう", 700, 150, DEEP, t, 0.45)
    text(img, "ございます", 880, 150, NAVY, t, 0.7)
    # kagami-mochi (simple drawn shapes)
    p = prog(t, 1.0)
    if p > 0:
        o = int((1 - p) * 80)
        d.rounded_rectangle((330, 1400 + o, 750, 1470 + o), radius=12, fill=BOXD)
        d.rectangle((300, 1370 + o, 780, 1410 + o), fill=BOX)
        d.ellipse((350, 1250 + o, 730, 1390 + o), fill=WHITE, outline=NAVY, width=8)
        d.ellipse((410, 1150 + o, 670, 1280 + o), fill=WHITE, outline=NAVY, width=8)
        d.ellipse((480, 1060 + o, 600, 1180 + o), fill=ORANGE, outline=NAVY, width=8)
        d.polygon([(540, 1070 + o), (585, 1030 + o), (600, 1062 + o)], fill=GREEN)
    return img


def album(d, x, y, w, h, col):
    d.rounded_rectangle((x, y, x + w, y + h), radius=18, fill=col, outline=WHITE, width=7)
    d.rectangle((x + 28, y, x + 46, y + h), fill=GOLD)
    d.rounded_rectangle((x + 80, y + 50, x + w - 40, y + h - 90), radius=8, fill=WHITE)
    d.polygon([(x + 95, y + h - 105), (x + 170, y + 110), (x + 250, y + h - 105)], fill=GREEN)
    d.ellipse((x + w - 120, y + 70, x + w - 70, y + 120), fill=ORANGE)


def drawing(d, x, y, w, h):
    d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=WHITE)
    d.ellipse((x + 30, y + 30, x + 110, y + 110), fill=RED)
    hx, hy = x + w // 2 - 10, y + h - 50
    d.rectangle((hx, hy - 110, hx + 150, hy), fill=GOLD)
    d.polygon([(hx - 20, hy - 110), (hx + 75, hy - 190), (hx + 170, hy - 110)], fill=ORANGE)
    d.line((x + 20, y + h - 40, x + w - 20, y + h - 40), fill=GREEN, width=12)


def letter(d, x, y, w, h):
    d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=CREAM)
    d.line((x, y, x + w // 2, y + h // 2, x + w, y), fill=BOXD, width=7)
    d.ellipse((x + w // 2 - 22, y + h // 2 - 22, x + w // 2 + 22, y + h // 2 + 22), fill=RED)


def s2(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    text(img, "お正月に見返す", 340, 104, WHITE, t, 0.0)
    text(img, "思い出の品", 500, 160, ORANGE, t, 0.25)
    items = [(0.7, lambda d, o: album(d, 90 - o, 700, 400, 330, (60, 90, 140))),
             (1.1, lambda d, o: drawing(d, 590 + o, 680, 390, 340)),
             (1.5, lambda d, o: letter(d, 350, 1090 + o, 380, 230))]
    for st, fn in items:
        p = prog(t, st)
        if p <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        fn(ImageDraw.Draw(layer), int((1 - p) * 120))
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(layer)
    text(img, "アルバム・子どもの作品・手紙", 1440, 66, WHITE, t, 1.9, black=False)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), SKY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "増えていくけど", 340, 110, NAVY, t, 0.0)
    # growing stack of albums / boxes on a shelf
    d.rectangle((120, 1200, 960, 1226), fill=NAVY)
    cols = [(60, 90, 140), DEEP, GREEN, RED, NAVY, BOXD, (60, 90, 140), DEEP]
    for i in range(8):
        p = prog(t, 0.3 + i * 0.2, 0.35)
        if p <= 0:
            continue
        x = 160 + i * 96
        h = 330 + (i * 53) % 110
        y = 1200 - h - int((1 - p) * 700)
        d.rounded_rectangle((x, y, x + 84, y + h), radius=10, fill=cols[i], outline=WHITE, width=5)
        d.rectangle((x + 14, y + 40, x + 70, y + 70), fill=GOLD)
    text(img, "捨てられない", 1400, 150, DEEP, t, 2.0)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "思い出は", 330, 120, WHITE, t, 0.0)
    text(img, "預ける", 510, 190, NAVY, t, 0.25)
    rows = [("冷暖房・除湿機", "完備の屋内型"), ("防犯カメラ・SECOM", "ICカードキー")]
    for i, (a, b) in enumerate(rows):
        q = prog(t, 0.8 + i * 0.5)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 740 + i * 360
        o = int((1 - q) * 90)
        dl.rounded_rectangle((80, y + o, 1000, y + 300 + o), radius=44, fill=CREAM)
        dl.rounded_rectangle((80, y + o, 120, y + 300 + o), radius=20, fill=NAVY)
        dl.text((560, y + 100 + o), a, font=font(84), fill=NAVY, anchor="mm")
        dl.text((560, y + 210 + o), b, font=font(62, False), fill=GREY, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 210), fill=NAVY)
    d.rectangle((0, 1600, W, H), fill=NAVY)
    text(img, "今年もよろしく", 340, 92, NAVY, t, 0.0)
    text(img, "お願いします", 460, 92, NAVY, t, 0.15)
    q = prog(t, 0.4)
    if q > 0:
        d.rounded_rectangle((70, 580, 1010, 990), radius=50, fill=NAVY)
        d.rounded_rectangle((70, 580, 1010, 610), radius=14, fill=ORANGE)
    text(img, "DSトランクルーム", 720, 100, WHITE, t, 0.5)
    text(img, "代沢", 870, 140, ORANGE, t, 0.65)
    text(img, "池ノ上駅から徒歩30秒", 1100, 80, NAVY, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1260, 82, ORANGE, WHITE, t, 1.25, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1420, 56, GREY, t, 1.55, black=False)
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
