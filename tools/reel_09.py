"""Reel 09: クリスマスツリー・季節の飾り（出番が終わったら預けて部屋すっきり）."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
MID = (40, 62, 100)
GREEN = (46, 125, 90)
GREEND = (34, 98, 72)
GOLD = (255, 210, 110)


def star(d, cx, cy, r, col):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)


def tree(d, cx, by, s, t=0.0, lights=True, top=True):
    """tree standing on y=by; s = overall height."""
    tw = s * 0.09
    d.rectangle((cx - tw, by - s * 0.14, cx + tw, by), fill=BOXD)
    tiers = [(0.14, 0.52, 0.36), (0.36, 0.72, 0.29), (0.56, 0.94, 0.21)]
    for i, (b0, b1, hw) in enumerate(tiers):
        d.polygon([(cx - s * hw, by - s * b0), (cx + s * hw, by - s * b0), (cx, by - s * b1)],
                  fill=GREEN if i % 2 == 0 else GREEND)
    if lights:
        pts = [(-0.2, 0.2), (0.05, 0.24), (0.22, 0.19), (-0.1, 0.4), (0.12, 0.43), (-0.03, 0.6), (0.07, 0.7), (-0.13, 0.28), (0.0, 0.5)]
        for k, (dx, dy) in enumerate(pts):
            on = math.sin(t * 5 + k * 1.7) > -0.2
            r = s * 0.022
            col = (GOLD, ORANGE, WHITE)[k % 3] if on else GREEND
            d.ellipse((cx + s * dx - r, by - s * dy - r, cx + s * dx + r, by - s * dy + r), fill=col)
    if top:
        star(d, cx, by - s * 0.96, s * 0.075, GOLD)


def snow(d, t, col, n=26):
    for k in range(n):
        x = (k * 197 + 60) % W
        y = (k * 331 + t * (70 + k % 5 * 18)) % 1300 + 240
        r = 5 + k % 3 * 3
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    snow(d, t, MID)
    d.rectangle((0, 1440, W, 1520), fill=MID)
    p = prog(t, 0.7, 0.6)
    if p > 0:
        tree(d, 540, 1440, int(590 * p) + 1, t)
    text(img, "クリスマスツリー、", 350, 100, WHITE, t, 0.0)
    text(img, "出番は年に", 510, 112, WHITE, t, 0.25)
    text(img, "数週間だけ。", 670, 130, ORANGE, t, 0.5)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "しまう場所、", 350, 124, WHITE, t, 0.0)
    text(img, "困っていませんか？", 520, 104, NAVY, t, 0.25)
    # closet frame, stuffed
    p = prog(t, 0.5, 0.4)
    if p > 0:
        d.rounded_rectangle((170, 700, 910, 1470), radius=30, fill=NAVY)
        d.rounded_rectangle((200, 730, 880, 1440), radius=16, fill=CREAM)
        d.rectangle((200, 1050, 880, 1070), fill=NAVY)
    spec = [(220, 1250, 230, 190, 0.8), (460, 1230, 210, 210, 0.95), (680, 1260, 190, 180, 1.1),
            (230, 870, 200, 180, 1.3), (640, 850, 220, 200, 1.45)]
    for x, y, w, h, st in spec:
        q = prog(t, st, 0.4)
        if q > 0:
            box(d, x, int(y - (1 - q) * 240), w, h)
    q = prog(t, 1.8, 0.5)
    if q > 0:  # long tree box that does not fit: sticks out, wobbling
        wob = int(math.sin(t * 7) * 8)
        x0 = 380 + wob
        d.rounded_rectangle((x0, 640 + int((1 - q) * 300), x0 + 200, 1050), radius=14, fill=BOX, outline=BOXD, width=6)
        d2 = ImageDraw.Draw(img)
        tree(d2, x0 + 100, 1000, 300, t, lights=False)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "季節の飾りは預けて", 350, 100, NAVY, t, 0.0)
    text(img, "お部屋すっきり。", 520, 126, ORANGE, t, 0.25)
    d.rectangle((0, 1440, W, 1520), fill=NAVY)
    # storage room on the right
    p = prog(t, 0.6, 1.3)
    x = 90 + int(p * 560)
    if p < 1:
        # box with tree top peeking, plus an ornament box, sliding in
        tree(d, x + 130, 1220, 330, t, lights=False)
        box(d, x, 1200, 260, 240)
    d.rounded_rectangle((640, 800, 1000, 1440), radius=24, fill=NAVY)
    d.rounded_rectangle((680, 850, 960, 1440), radius=10, fill=MID)
    for k in range(6):
        d.line((680, 900 + k * 90, 960, 900 + k * 90), fill=NAVY, width=6)
    d.ellipse((930, 1150, 950, 1170), fill=ORANGE)
    q = prog(t, 2.0, 0.5)
    if q > 0:  # tidy room: sofa + sparkle
        ox = int((1 - q) * -300)
        d.rounded_rectangle((110 + ox, 1220, 560 + ox, 1400), radius=40, fill=ORANGE)
        d.rounded_rectangle((90 + ox, 1130, 580 + ox, 1300), radius=50, fill=(255, 170, 90))
        d.rectangle((140 + ox, 1400, 170 + ox, 1440), fill=NAVY)
        d.rectangle((500 + ox, 1400, 530 + ox, 1440), fill=NAVY)
        star(d, 200, 900, 34 * q, GOLD)
        star(d, 420, 800, 24 * q, ORANGE)
        star(d, 520, 980, 18 * q, GOLD)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "来年の出し入れも", 340, 96, WHITE, t, 0.0)
    text(img, "気軽に。", 490, 130, ORANGE, t, 0.2)
    p = prog(t, 0.4, 1.4)
    if p > 0:
        d.rounded_rectangle((150, 700, 166, 700 + int(700 * p)), radius=8, fill=MID)
    rows = [("池ノ上駅から", "徒歩30秒"), ("24時間365日", "出し入れ自由"), ("冷暖房・除湿機", "完備の屋内型")]
    for i, (a, b) in enumerate(rows):
        q = prog(t, 0.5 + i * 0.45)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 780 + i * 270
        off = int((1 - q) * 100)
        dl.ellipse((158 - 46, y - 46, 158 + 46, y + 46), fill=ORANGE)
        dl.text((158, y - 4), str(i + 1), font=font(56), fill=WHITE, anchor="mm")
        dl.text((260 + off, y - 50), a, font=font(58, False), fill=CREAM, anchor="lm")
        dl.text((260 + off, y + 44), b, font=font(92), fill=WHITE, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    q = prog(t, 0.0)
    tree(d, 540, 720, int(400 * q) + 1, t)
    text(img, "季節のモノの置き場所に。", 820, 80, NAVY, t, 0.3)
    p = prog(t, 0.6)
    if p > 0:
        d.rounded_rectangle((80, 930, 1000, 1500), radius=60, fill=NAVY)
    text(img, "まずは内覧から", 1050, 84, WHITE, t, 0.7)
    pill(img, "24時間WEB内覧予約", 1220, 70, ORANGE, WHITE, t, 0.9, padx=40)
    text(img, "DSトランクルーム代沢", 1390, 76, WHITE, t, 1.15)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.6), (s3, 3.8), (s4, 4.4), (s5, 3.8)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        ims += [s2(1.5).convert("RGB").resize((360, 640)), s3(1.2).convert("RGB").resize((360, 640))]
        s = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
