"""Reel 14: 実家の片付け（年末年始の帰省・捨てるか迷う思い出の品は、いったん預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
MID = (40, 62, 100)
ROOF = (176, 82, 52)
WALL = (255, 247, 234)
GOLD = (255, 205, 90)
GREEN = (120, 180, 150)
BLUE = (150, 190, 225)


def house(d, cx, base, w, h, t):
    """Simple drawn house (roof + wall) filled with small boxes."""
    x0, x1 = cx - w // 2, cx + w // 2
    top = base - h
    d.polygon([(x0 - 50, top), (cx, top - 250), (x1 + 50, top)], fill=NAVY)
    d.rectangle((cx + 150, top - 210, cx + 210, top - 80), fill=NAVY)
    d.rectangle((x0, top, x1, base), fill=WALL)
    d.rectangle((x0, base - 14, x1, base), fill=NAVY)
    # boxes piling up inside
    spec = [(0, 0, 170, 130), (180, 0, 150, 150), (340, 0, 190, 120), (540, 0, 140, 140),
            (60, 135, 160, 120), (240, 155, 170, 110), (430, 125, 180, 130),
            (150, 260, 170, 110), (350, 262, 160, 115)]
    for k, (bx, by, bw, bh) in enumerate(spec):
        q = prog(t, 0.9 + k * 0.16, 0.35)
        if q > 0:
            yy = base - 14 - by - bh - int((1 - q) * 400)
            if yy > top - 10:
                box(d, x0 + 20 + bx, max(top + 6, yy), bw, bh)


def s1(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    pill(img, "年末年始の帰省に", 320, 64, WHITE, NAVY, t, 0.0, padx=44, pady=24)
    text(img, "実家の片付け、", 500, 132, WHITE, t, 0.25)
    text(img, "進んでいますか？", 670, 112, NAVY, t, 0.55)
    p = prog(t, 0.5, 0.5)
    if p > 0:
        house(d, W // 2, 1490, 720, 420, t)
    return img


def frame(d, cx, cy, w, h, col):
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), radius=12, fill=WHITE, outline=col, width=14)


def item_album(d, cx, cy):
    d.rounded_rectangle((cx - 110, cy - 90, cx + 110, cy + 90), radius=14, fill=GREEN)
    d.rectangle((cx - 110, cy - 90, cx - 78, cy + 90), fill=(86, 140, 114))
    d.rounded_rectangle((cx - 40, cy - 44, cx + 70, cy + 30), radius=6, fill=WHITE)
    d.polygon([(cx - 30, cy + 22), (cx + 5, cy - 18), (cx + 30, cy + 8), (cx + 45, cy - 6), (cx + 62, cy + 22)], fill=BLUE)


def item_trophy(d, cx, cy):
    d.pieslice((cx - 70, cy - 150, cx + 70, cy + 10), 0, 180, fill=GOLD)
    d.rectangle((cx - 70, cy - 100, cx + 70, cy - 70), fill=GOLD)
    d.arc((cx - 110, cy - 100, cx - 40, cy - 30), 90, 270, fill=GOLD, width=14)
    d.arc((cx + 40, cy - 100, cx + 110, cy - 30), 270, 90, fill=GOLD, width=14)
    d.rectangle((cx - 12, cy + 6, cx + 12, cy + 56), fill=GOLD)
    d.rounded_rectangle((cx - 64, cy + 54, cx + 64, cy + 92), radius=8, fill=NAVY)


def item_art(d, cx, cy):
    frame(d, cx, cy, 220, 180, ROOF)
    d.ellipse((cx - 70, cy - 55, cx - 20, cy - 5), fill=ORANGE)
    d.polygon([(cx - 80, cy + 60), (cx - 10, cy - 10), (cx + 40, cy + 60)], fill=GREEN)
    d.polygon([(cx + 0, cy + 60), (cx + 50, cy + 5), (cx + 88, cy + 60)], fill=BLUE)


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "捨てるか迷う", 340, 120, NAVY, t, 0.0)
    text(img, "思い出の品", 530, 170, ORANGE, t, 0.3)
    items = [(item_album, "アルバム"), (item_trophy, "賞状・記念品"), (item_art, "子どもの作品")]
    for k, (fn, label) in enumerate(items):
        q = prog(t, 0.8 + k * 0.4)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 830 + k * 255 + int((1 - q) * 60)
        left = True
        dl.rounded_rectangle((90, y - 115, 990, y + 115), radius=40, fill=WHITE, outline=(232, 220, 200), width=5)
        ix = 250 if left else 830
        fn(dl, ix, y + (30 if fn is item_trophy else 0))
        dl.text((420 if left else 130, y), label, font=font(68), fill=NAVY, anchor="lm")
        # question mark badge
        bx = 910
        if t > 1.9 + k * 0.15:
            dl.ellipse((bx - 46, y - 46, bx + 46, y + 46), fill=ORANGE)
            dl.text((bx, y - 4), "？", font=font(58), fill=WHITE, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "迷ったら、", 330, 100, WHITE, t, 0.0, black=False)
    text(img, "いったん", 500, 150, WHITE, t, 0.25)
    text(img, "預ける。", 700, 200, ORANGE, t, 0.5)
    # a big box: items drop in, then lid closes
    bx, by, bw, bh = 290, 1060, 500, 330
    for k, col in enumerate([GREEN, GOLD, BLUE]):
        q = prog(t, 1.0 + k * 0.3, 0.5)
        if 0 < q < 1:
            cx = bx + 130 + k * 120
            cy = 860 + int(q * 260)
            d.rounded_rectangle((cx - 50, cy - 40, cx + 50, cy + 40), radius=10, fill=col)
    d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=16, fill=BOX, outline=BOXD, width=8)
    d.rectangle((bx + bw // 2 - 30, by, bx + bw // 2 + 30, by + bh), fill=(236, 206, 160))
    lid = prog(t, 2.0, 0.4)
    ang = (1 - lid) * 70
    # lid as two flaps
    L = bw // 2
    for sgn, hx in ((-1, bx), (1, bx + bw)):
        ex = hx - sgn * L * math.cos(math.radians(ang)) * -1 if False else hx + (-sgn) * (-1) * 0
        tipx = hx - sgn * (-L) * math.cos(math.radians(ang)) if False else hx + (L * math.cos(math.radians(ang))) * (1 if sgn < 0 else -1)
        tipy = by - L * math.sin(math.radians(ang))
        d.line((hx, by, tipx, tipy), fill=BOXD, width=22)
    if lid > 0.95:
        d.rounded_rectangle((bx + 150, by + 120, bx + bw - 150, by + 230), radius=10, fill=WHITE)
        d.text((bx + bw // 2, by + 172), "思い出", font=font(56), fill=NAVY, anchor="mm")
    pill(img, "ゆっくり決めれば大丈夫", 1470, 68, WHITE, NAVY, t, 2.3, padx=44, pady=26)
    return img


def check_row(img, t, st, cy, a, b):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * 80)
    x = 110
    d.rounded_rectangle((x, cy - 60 + off, x + 120, cy + 60 + off), radius=26, fill=ORANGE)
    d.line((x + 28, cy + 2 + off, x + 52, cy + 28 + off), fill=WHITE, width=16)
    d.line((x + 52, cy + 28 + off, x + 94, cy - 26 + off), fill=WHITE, width=16)
    d.text((x + 160, cy - 34 + off), a, font=font(70), fill=NAVY, anchor="lm")
    d.text((x + 162, cy + 46 + off), b, font=font(44, False), fill=GREY, anchor="lm")
    d.line((x, cy + 110 + off, 970, cy + 110 + off), fill=(232, 220, 200), width=4)
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 560), fill=ORANGE)
    text(img, "大切なモノだから", 330, 80, WHITE, t, 0.0, black=False)
    text(img, "安心の屋内型", 460, 124, NAVY, t, 0.25)
    check_row(img, t, 0.6, 720, "冷暖房・除湿機 完備", "一年を通して空調")
    check_row(img, t, 1.0, 950, "防犯カメラ・SECOM", "24時間監視・ICカードキー")
    check_row(img, t, 1.4, 1180, "24時間365日", "いつでも出し入れ自由")
    check_row(img, t, 1.8, 1410, "駅から徒歩30秒", "池ノ上駅すぐ・世田谷区代沢")
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "思い出は、", 330, 96, WHITE, t, 0.0, black=False)
    text(img, "急いで捨てない。", 470, 112, ORANGE, t, 0.25)
    p = prog(t, 0.6, 0.4)
    if p > 0:
        d.rounded_rectangle((70, 640, 1010, 1500), radius=56, fill=CREAM)
    text(img, "まずは内覧から", 770, 96, NAVY, t, 0.7)
    pill(img, "24時間WEB内覧予約", 960, 76, ORANGE, WHITE, t, 0.95, padx=44, pady=32)
    text(img, "DSトランクルーム代沢", 1200, 84, NAVY, t, 1.2)
    text(img, "池ノ上駅から徒歩30秒", 1340, 56, GREY, t, 1.4, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.6), (s3, 3.6), (s4, 4.2), (s5, 3.8)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        ims += [s3(1.5).convert("RGB").resize((360, 640))]
        s = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
