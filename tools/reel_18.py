"""Reel 18: 冬の結露・湿気（冷暖房・除湿機完備の屋内型で大切なモノを預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
NAVY2 = (40, 62, 100)
PANE = (176, 205, 232)
DROP = (120, 175, 225)


def drop(d, cx, cy, r, col):
    d.polygon([(cx, cy - int(r * 2.1)), (cx - int(r * 0.92), cy - int(r * 0.35)), (cx + int(r * 0.92), cy - int(r * 0.35))], fill=col)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "冬の窓に…", 310, 84, WHITE, t, 0.0, black=False)
    text(img, "結露", 490, 220, ORANGE, t, 0.25)
    text(img, "押し入れの湿気、", 720, 92, WHITE, t, 0.6)
    text(img, "気になりませんか？", 850, 96, WHITE, t, 0.8)
    p = prog(t, 0.9, 0.5)
    if p > 0:
        x0, y0, x1, y1 = 240, 980, 840, 1490
        d.rounded_rectangle((x0 - 24, y0 - 24, x1 + 24, y1 + 24), radius=20, fill=CREAM)
        d.rectangle((x0, y0, x1, y1), fill=PANE)
        d.rectangle((536, y0, 544 + 8, y1), fill=CREAM)
        d.rectangle((x0, 1228, x1, 1244), fill=CREAM)
        spec = [(300, 0.0, 16), (380, 0.5, 12), (470, 0.2, 18), (610, 0.7, 14), (700, 0.1, 17), (780, 0.45, 12)]
        for x, ph, r in spec:
            k = ((t * 0.32 + ph) % 1.0)
            y = y0 + 60 + int(k * (y1 - y0 - 90))
            d.line((x, y0 + 20, x, y - r), fill=(200, 222, 242), width=5)
            drop(d, x, y, r, WHITE)
    return img


def ic_hanger(d, cx, cy):
    d.arc((cx - 18, cy - 70, cx + 18, cy - 34), 180, 90, fill=WHITE, width=9)
    d.line((cx, cy - 34, cx - 70, cy + 34), fill=WHITE, width=10)
    d.line((cx, cy - 34, cx + 70, cy + 34), fill=WHITE, width=10)
    d.line((cx - 70, cy + 34, cx + 70, cy + 34), fill=WHITE, width=10)


def ic_book(d, cx, cy):
    d.polygon([(cx - 72, cy - 50), (cx - 6, cy - 34), (cx - 6, cy + 56), (cx - 72, cy + 40)], fill=WHITE)
    d.polygon([(cx + 72, cy - 50), (cx + 6, cy - 34), (cx + 6, cy + 56), (cx + 72, cy + 40)], fill=WHITE)
    for i in range(3):
        d.line((cx + 20, cy - 14 + i * 24, cx + 58, cy - 22 + i * 24), fill=ORANGE, width=6)


def ic_album(d, cx, cy):
    d.rounded_rectangle((cx - 64, cy - 52, cx + 64, cy + 52), radius=8, outline=WHITE, width=10)
    d.polygon([(cx - 46, cy + 34), (cx - 10, cy - 10), (cx + 14, cy + 16), (cx + 28, cy + 2), (cx + 46, cy + 34)], fill=WHITE)
    d.ellipse((cx + 16, cy - 34, cx + 38, cy - 12), fill=ORANGE)


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "湿気が気になるモノ", 320, 88, NAVY, t, 0.0, black=False)
    text(img, "ありませんか？", 460, 116, ORANGE, t, 0.25)
    items = [(200, "服", ic_hanger), (540, "本", ic_book), (880, "アルバム", ic_album)]
    for i, (cx, lab, ic) in enumerate(items):
        q = prog(t, 0.6 + i * 0.25)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        off = int((1 - q) * 90)
        cy = 780 + off
        d.ellipse((cx - 140, cy - 140, cx + 140, cy + 140), fill=NAVY)
        ic(d, cx, cy)
        drop(d, cx + 100, cy - 100, 26, DROP)
        d.text((cx, cy + 210), lab, font=font(66), fill=NAVY, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    text(img, "大切なモノほど", 1230, 100, NAVY, t, 1.4)
    text(img, "置き場所が大事", 1370, 110, ORANGE, t, 1.6)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "DSトランクルーム代沢は", 310, 72, WHITE, t, 0.0, black=False)
    text(img, "冷暖房", 480, 170, NAVY, t, 0.25)
    text(img, "除湿機", 680, 170, NAVY, t, 0.45)
    text(img, "完備の屋内型", 870, 116, WHITE, t, 0.7)
    p = prog(t, 0.9, 0.5)
    if p > 0:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        dl.rounded_rectangle((230, 1040, 850, 1220), radius=36, fill=WHITE)
        dl.rounded_rectangle((270, 1160, 810, 1190), radius=12, fill=NAVY)
        dl.ellipse((770, 1080, 800, 1110), fill=ORANGE)
        for j, x in enumerate((360, 540, 720)):
            pts = []
            for k in range(0, 220, 8):
                pts.append((x + 26 * math.sin(k / 34.0 + t * 4 + j), 1260 + k))
            dl.line(pts, fill=WHITE, width=12, joint="curve")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(layer)
    return img


def tile(img, t, st, x, y, a, b):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    s = 0.85 + 0.15 * q
    w = int(430 * s)
    cx, cy = x + 215, y + 215
    d.rounded_rectangle((cx - w // 2, cy - w // 2, cx + w // 2, cy + w // 2), radius=44, fill=NAVY)
    d.rounded_rectangle((cx - 60, cy - 150, cx + 60, cy - 138), radius=6, fill=ORANGE)
    d.text((cx, cy - 40), a, font=font(74), fill=ORANGE, anchor="mm")
    d.text((cx, cy + 70), b, font=font(40, False), fill=WHITE, anchor="mm")
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "通いやすくて、安心", 330, 96, NAVY, t, 0.0)
    tile(img, t, 0.4, 90, 480, "徒歩30秒", "池ノ上駅から")
    tile(img, t, 0.65, 560, 480, "24時間", "365日出し入れ自由")
    tile(img, t, 0.9, 90, 950, "防犯カメラ", "24時間監視")
    tile(img, t, 1.15, 560, 950, "SECOM", "ICカードキー")
    text(img, "世田谷区代沢", 1460, 50, GREY, t, 1.4, black=False)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "この冬、大切なモノは", 320, 80, WHITE, t, 0.0, black=False)
    text(img, "屋内型へ", 490, 170, ORANGE, t, 0.25)
    p = prog(t, 0.6, 0.4)
    if p > 0:
        d.rounded_rectangle((90, 690, 990, 1380), radius=50, fill=CREAM)
        d.rounded_rectangle((90, 690, 990, 720), radius=14, fill=ORANGE)
    text(img, "まずは内覧から", 830, 92, NAVY, t, 0.65)
    pill(img, "24時間WEB内覧予約", 1010, 76, ORANGE, WHITE, t, 0.9, padx=44, pady=32)
    text(img, "DSトランクルーム代沢", 1190, 80, NAVY, t, 1.15)
    text(img, "池ノ上駅から徒歩30秒", 1285, 50, GREY, t, 1.35, black=False)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.6), (s3, 3.6), (s4, 3.8), (s5, 4.0)]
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
