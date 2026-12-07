"""Reel 10: 本・漫画（本棚からあふれた本は預ける・空調と除湿の屋内型）."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
MID = (40, 62, 100)
TEAL = (62, 140, 150)
RED = (214, 92, 72)
GOLD = (255, 210, 110)
WOOD = (176, 128, 72)
COLS = [ORANGE, TEAL, NAVY, RED, GOLD, MID, BOX]


def spine(d, x, by, w, h, col):
    """a standing book: bottom-left at (x, by)."""
    d.rounded_rectangle((x, by - h, x + w, by), radius=6, fill=col)
    band = WHITE if col not in (GOLD, BOX) else NAVY
    d.rectangle((x + 6, by - h + 26, x + w - 6, by - h + 38), fill=band)
    d.rectangle((x + 6, by - 44, x + w - 6, by - 36), fill=band)


def row(d, x, by, n, seed, hmin=150, hmax=200, upto=None):
    k = 0
    while k < n:
        w = 34 + (seed * 7 + k * 13) % 22
        h = hmin + (seed * 11 + k * 29) % (hmax - hmin)
        if upto is None or k < upto:
            spine(d, x, by, w, h, COLS[(seed + k * 3) % len(COLS)])
        x += w + 4
        k += 1
    return x


def flat(d, cx, by, w, h, col):
    """a book lying flat, centered on cx, bottom at by."""
    d.rounded_rectangle((cx - w // 2, by - h, cx + w // 2, by), radius=6, fill=col)
    d.rectangle((cx - w // 2 + 8, by - h + 8, cx + w // 2 - 20, by - 8), fill=CREAM)
    d.rectangle((cx - w // 2, by - h, cx - w // 2 + 16, by), fill=col)


def pile(d, cx, by, n, seed, p=1.0):
    y = by
    for k in range(int(n * p + 0.001)):
        w = 190 + (seed * 13 + k * 37) % 70
        h = 36 + (seed + k) % 3 * 6
        flat(d, cx + ((seed + k * 5) % 5 - 2) * 9, y, w, h, COLS[(seed + k * 2) % len(COLS)])
        y -= h + 3
    return y


def drop(d, cx, cy, r, col):
    d.polygon([(cx, cy - r * 1.9), (cx - r * 0.86, cy - r * 0.35), (cx + r * 0.86, cy - r * 0.35)], fill=col)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)


def s1(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "本・漫画、", 340, 130, NAVY, t, 0.0)
    text(img, "本棚から", 510, 118, NAVY, t, 0.25)
    text(img, "あふれていませんか？", 680, 92, ORANGE, t, 0.5)
    # shelf (left) completely full, piles on the floor (right)
    d.rectangle((0, 1470, W, 1520), fill=NAVY)
    d.rounded_rectangle((70, 850, 560, 1470), radius=16, fill=WOOD)
    for i in range(3):
        y0 = 870 + i * 200
        d.rectangle((90, y0, 540, y0 + 180), fill=(236, 206, 160))
        p = prog(t, 0.3 + i * 0.2, 0.6)
        row(d, 96, y0 + 180, 10, i * 3 + 1, 120, 168, upto=int(10 * p))
    for i, (cx, n, st) in enumerate([(700, 9, 1.1), (920, 6, 1.5)]):
        p = prog(t, st, 0.9)
        if p > 0:
            top = pile(d, cx, 1470, n, i * 4 + 2, p)
            if p >= 1 and i == 0:
                wob = math.sin(t * 6) * 6
                flat(d, cx + int(wob) + 20, top, 200, 40, RED)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "捨てられない本は、", 340, 100, WHITE, t, 0.0)
    text(img, "預けるという選択。", 510, 112, ORANGE, t, 0.25)
    d.rectangle((0, 1440, W, 1520), fill=MID)
    # open box in the middle, books dropping in
    bx, by, bw, bh = 290, 1060, 500, 380
    for k in range(5):
        st = 0.7 + k * 0.4
        p = prog(t, st, 0.45)
        if 0 < p < 1:
            y = int(640 + p * 470)
            flat(d, 540 + (k % 3 - 1) * 60, y, 240, 46, COLS[(k * 2) % len(COLS)])
    # flaps
    d.polygon([(bx, by), (bx - 90, by - 110), (bx + 60, by - 110), (bx + 150, by)], fill=BOXD)
    d.polygon([(bx + bw, by), (bx + bw + 90, by - 110), (bx + bw - 60, by - 110), (bx + bw - 150, by)], fill=BOXD)
    d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=14, fill=BOX, outline=BOXD, width=6)
    d.rectangle((bx + bw // 2 - 26, by, bx + bw // 2 + 26, by + bh), fill=(236, 206, 160))
    p = prog(t, 0.5)
    if p > 0:
        d.rounded_rectangle((bx + 60, by + 150, bx + bw - 60, by + 290), radius=14, fill=WHITE)
        d.text((bx + bw // 2, by + 218), "本・漫画", font=font(76), fill=NAVY, anchor="mm")
    # count of stored books as small stars
    n = sum(1 for k in range(5) if prog(t, 0.7 + k * 0.4, 0.45) >= 1)
    for k in range(n):
        d.ellipse((330 + k * 90, 780, 390 + k * 90, 840), fill=ORANGE)
        d.line((346 + k * 90, 810, 356 + k * 90, 822), fill=WHITE, width=8)
        d.line((356 + k * 90, 822, 376 + k * 90, 798), fill=WHITE, width=8)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "本は、湿気が苦手。", 340, 108, WHITE, t, 0.0)
    # big open book
    p = prog(t, 0.3, 0.5)
    if p > 0:
        cx, cy = 540, 760
        d.polygon([(cx, cy - 120), (cx - 300, cy - 160), (cx - 300, cy + 110), (cx, cy + 150)], fill=WHITE)
        d.polygon([(cx, cy - 120), (cx + 300, cy - 160), (cx + 300, cy + 110), (cx, cy + 150)], fill=CREAM)
        for k in range(4):
            d.line((cx - 260, cy - 100 + k * 50, cx - 40, cy - 72 + k * 50), fill=BOX, width=8)
            d.line((cx + 40, cy - 72 + k * 50, cx + 260, cy - 100 + k * 50), fill=BOX, width=8)
        d.line((cx, cy - 120, cx, cy + 150), fill=NAVY, width=8)
    # droplets that fade away when the card appears
    q = prog(t, 1.5, 0.6)
    for k, (dx, dy) in enumerate([(-380, -180), (390, -120), (-400, 120), (380, 160)]):
        a = prog(t, 0.6 + k * 0.12, 0.3)
        r = int(38 * a * (1 - q))
        if r > 2:
            drop(d, 540 + dx, 760 + dy + int(math.sin(t * 3 + k) * 10), r, (255, 226, 190))
    p = prog(t, 1.5)
    if p > 0:
        d.rounded_rectangle((80, 1020, 1000, 1490), radius=56, fill=NAVY)
    text(img, "冷暖房・除湿機", 1140, 108, WHITE, t, 1.6)
    text(img, "完備の屋内型", 1290, 108, ORANGE, t, 1.8)
    text(img, "トランクルームです", 1420, 60, CREAM, t, 2.0, black=False)
    return img


def card(img, t, st, y, kind, a, b):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * 90)
    d.rounded_rectangle((80, y + off, 1000, y + 330 + off), radius=48, fill=NAVY)
    cx, cy = 220, y + 165 + off
    d.ellipse((cx - 92, cy - 92, cx + 92, cy + 92), fill=ORANGE)
    if kind == "pin":
        d.polygon([(cx, cy + 62), (cx - 44, cy - 4), (cx + 44, cy - 4)], fill=WHITE)
        d.ellipse((cx - 48, cy - 62, cx + 48, cy + 34), fill=WHITE)
        d.ellipse((cx - 18, cy - 32, cx + 18, cy + 4), fill=ORANGE)
    else:
        d.ellipse((cx - 58, cy - 58, cx + 58, cy + 58), outline=WHITE, width=11)
        d.line((cx, cy, cx, cy - 36), fill=WHITE, width=11)
        d.line((cx, cy, cx + 28, cy + 12), fill=WHITE, width=11)
    d.text((350, y + 105 + off), a, font=font(60, False), fill=CREAM, anchor="lm")
    d.text((350, y + 215 + off), b, font=font(96), fill=WHITE, anchor="lm")
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "読みたくなったら、", 340, 100, NAVY, t, 0.0)
    text(img, "すぐ取りに。", 500, 136, ORANGE, t, 0.2)
    card(img, t, 0.6, 690, "pin", "池ノ上駅から", "徒歩30秒")
    card(img, t, 1.1, 1080, "clock", "24時間365日", "出し入れ自由")
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    # tidy shelf row with room to spare
    q = prog(t, 0.0, 0.6)
    d.rounded_rectangle((200, 300, 880, 560), radius=16, fill=WOOD)
    d.rectangle((220, 320, 860, 540), fill=(236, 206, 160))
    row(d, 232, 540, 6, 5, 150, 196, upto=int(6 * q))
    if q >= 1:
        d.ellipse((640, 440, 740, 540), fill=TEAL)
        d.rectangle((684, 400, 696, 450), fill=(46, 125, 90))
        d.ellipse((660, 360, 720, 420), fill=(46, 125, 90))
    text(img, "本棚に、ゆとりを。", 690, 104, WHITE, t, 0.3)
    p = prog(t, 0.6)
    if p > 0:
        d.rounded_rectangle((80, 820, 1000, 1500), radius=60, fill=CREAM)
    text(img, "まずは内覧から", 950, 88, NAVY, t, 0.7)
    pill(img, "24時間WEB内覧予約", 1150, 72, ORANGE, WHITE, t, 0.9, padx=40)
    text(img, "DSトランクルーム代沢", 1370, 78, NAVY, t, 1.15)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.6), (s3, 3.8), (s4, 4.0), (s5, 3.8)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        ims += [s2(1.3).convert("RGB").resize((360, 640)), s3(1.2).convert("RGB").resize((360, 640))]
        s = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
