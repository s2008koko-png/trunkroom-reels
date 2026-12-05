"""Reel 08: 在宅ワーク（使わないモノを預けて、部屋に仕事スペースを）."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
PALE = (255, 200, 150)
MID = (40, 62, 100)


def laptop(d, cx, by, s, body=CREAM, screen=MID, glow=None):
    """laptop sitting on y=by; s = screen width."""
    h = s * 0.62
    d.rounded_rectangle((cx - s / 2, by - h - s * 0.05, cx + s / 2, by - s * 0.05), radius=int(s * 0.05), fill=body)
    m = s * 0.05
    d.rounded_rectangle((cx - s / 2 + m, by - h - s * 0.05 + m, cx + s / 2 - m, by - s * 0.05 - m), radius=int(s * 0.03), fill=screen)
    if glow:
        for k in range(3):
            yy = by - h + s * 0.12 + k * s * 0.13
            d.rounded_rectangle((cx - s * 0.32, yy, cx - s * 0.32 + s * (0.6, 0.42, 0.52)[k], yy + s * 0.05), radius=6, fill=glow)
    d.rounded_rectangle((cx - s * 0.62, by - s * 0.06, cx + s * 0.62, by), radius=int(s * 0.03), fill=body)


def desk(d, x0, x1, y, col, leg=None):
    d.rounded_rectangle((x0, y, x1, y + 34), radius=12, fill=col)
    for x in (x0 + 50, x1 - 80):
        d.rectangle((x, y + 34, x + 30, 1440), fill=leg or col)


def lamp(d, x, y, col, on=1.0, img=None):
    d.rectangle((x - 50, y - 16, x + 50, y), fill=col)
    d.line((x, y - 16, x, y - 190, x + 90, y - 260), fill=col, width=16, joint="curve")
    d.polygon([(x + 50, y - 300), (x + 150, y - 250), (x + 170, y - 190), (x + 40, y - 240)], fill=col)
    if img is not None and on > 0:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        dl.polygon([(x + 60, y - 225), (x + 160, y - 195), (x + 330, y), (x - 40, y)], fill=(255, 220, 140, int(90 * on)))
        img.alpha_composite(layer)


def s1(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "在宅ワーク、", 350, 132, WHITE, t, 0.0)
    text(img, "集中できる場所", 530, 118, NAVY, t, 0.25)
    text(img, "ありますか？", 700, 132, WHITE, t, 0.5)
    d.rectangle((0, 1440, W, 1520), fill=NAVY)
    p = prog(t, 0.8, 0.5)
    if p > 0:
        o = int((1 - p) * 600)
        box(d, 90, 1190 + o, 250, 250)
        box(d, 770, 1150 + o, 240, 290)
        box(d, 380, 1180 + o, 330, 260)
    q = prog(t, 1.3, 0.4)
    if q > 0:
        bob = int(abs(math.sin(t * 4)) * 10)
        laptop(d, 545, 1180 - bob - int((1 - q) * 500), 250, body=CREAM, screen=NAVY, glow=PALE)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "仕事スペースが", 340, 116, NAVY, t, 0.0)
    text(img, "モノで埋まってる…", 510, 96, ORANGE, t, 0.25)
    d.rectangle((0, 1440, W, 1520), fill=NAVY)
    desk(d, 140, 940, 1150, NAVY)
    laptop(d, 540, 1150, 200, body=GREY, screen=MID)
    spec = [(170, 930, 230, 220, 0.6), (620, 900, 290, 250, 0.8), (400, 960, 210, 190, 1.0),
            (250, 730, 250, 200, 1.25), (520, 710, 240, 190, 1.45), (780, 1250, 220, 190, 1.6)]
    for x, y, w, h, st in spec:
        p = prog(t, st, 0.45)
        if p > 0:
            box(d, x, int(y - (1 - p) * 1300), w, h)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "使わないモノは預けて", 330, 92, WHITE, t, 0.0)
    text(img, "部屋にデスクを。", 490, 124, ORANGE, t, 0.25)
    d.rectangle((0, 1440, W, 1520), fill=MID)
    p = prog(t, 0.5, 0.9)
    off = int(p * 1100)
    if p < 1:
        box(d, 170 + off, 930, 230, 220)
        box(d, 620 + off, 900, 290, 250)
        box(d, 400 + off, 960, 210, 190)
    q = prog(t, 1.3, 0.5)
    lamp(d, 250, 1150, ORANGE, on=q, img=img)
    d = ImageDraw.Draw(img)
    desk(d, 140, 940, 1150, CREAM)
    laptop(d, 590, 1150, 270, body=WHITE, screen=MID, glow=PALE if q > 0.5 else None)
    if q > 0:  # chair
        x = 820 + int((1 - q) * 300)
        d.rounded_rectangle((x, 1000, x + 36, 1300), radius=14, fill=ORANGE)
        d.rounded_rectangle((x - 150, 1280, x + 36, 1316), radius=14, fill=ORANGE)
        d.rectangle((x - 70, 1316, x - 50, 1440), fill=ORANGE)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "預け先は、", 330, 100, NAVY, t, 0.0)
    text(img, "すぐ近くに。", 480, 130, ORANGE, t, 0.2)
    rows = [("池ノ上駅から", "徒歩30秒"), ("24時間365日", "出し入れ自由"), ("冷暖房・除湿機", "完備の屋内型")]
    for i, (a, b) in enumerate(rows):
        p = prog(t, 0.5 + i * 0.45)
        if p <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        y = 640 + i * 280
        off = int((1 - p) * 140) * (1 if i % 2 else -1)
        d.rounded_rectangle((80 + off, y, 1000 + off, y + 236), radius=44, fill=NAVY)
        cx, cy = 210 + off, y + 118
        d.ellipse((cx - 72, cy - 72, cx + 72, cy + 72), fill=ORANGE)
        d.line((cx - 34, cy + 2, cx - 8, cy + 30, cx + 38, cy - 28), fill=WHITE, width=16, joint="curve")
        d.text((330 + off, y + 78), a, font=font(60, False), fill=CREAM, anchor="lm")
        d.text((330 + off, y + 160), b, font=font(76), fill=WHITE, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "おうちに、", 340, 116, WHITE, t, 0.0)
    text(img, "仕事スペースを。", 510, 116, ORANGE, t, 0.25)
    q = prog(t, 0.5)
    if q > 0:
        laptop(d, 540, 850 + int((1 - q) * 60), int(300 * q) + 1, body=CREAM, screen=MID, glow=PALE)
    p = prog(t, 0.9)
    if p > 0:
        d.rounded_rectangle((80, 990, 1000, 1500), radius=60, fill=CREAM)
    text(img, "まずは内覧から", 1100, 84, NAVY, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1260, 70, ORANGE, WHITE, t, 1.15, padx=40)
    text(img, "DSトランクルーム代沢", 1410, 76, NAVY, t, 1.4)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.8), (s3, 3.8), (s4, 4.6), (s5, 4.0)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        s = Image.new("RGB", (1800, 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
