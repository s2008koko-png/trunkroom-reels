"""Reel 19: ベビー用品（使う時期は短い・次に使う日まで預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
SKY = (176, 205, 232)


def stroller(d, cx, cy, s=1.0, body=NAVY, acc=ORANGE):
    R = int(150 * s)
    # hood (quarter pie) + basket (half pie)
    d.pieslice((cx - R, cy - R, cx + R, cy + R), 0, 180, fill=body)
    d.pieslice((cx - R, cy - R, cx + R, cy + R), 180, 270, fill=acc)
    # handle
    d.line((cx + R - 6, cy, cx + R + int(70 * s), cy - int(120 * s)), fill=body, width=int(16 * s))
    d.line((cx + R + int(40 * s), cy - int(124 * s), cx + R + int(110 * s), cy - int(116 * s)), fill=body, width=int(18 * s))
    # legs
    d.line((cx - int(60 * s), cy + R - 10, cx - int(90 * s), cy + R + int(70 * s)), fill=body, width=int(12 * s))
    d.line((cx + int(60 * s), cy + R - 10, cx + int(90 * s), cy + R + int(70 * s)), fill=body, width=int(12 * s))
    for wx in (cx - int(95 * s), cx + int(95 * s)):
        wy = cy + R + int(90 * s)
        r = int(44 * s)
        d.ellipse((wx - r, wy - r, wx + r, wy + r), fill=body)
        d.ellipse((wx - r // 3, wy - r // 3, wx + r // 3, wy + r // 3), fill=WHITE)


def s1(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "ベビー用品、", 330, 120, NAVY, t, 0.0)
    text(img, "使う時期は", 520, 96, NAVY, t, 0.3, black=False)
    text(img, "あっという間", 690, 150, ORANGE, t, 0.55)
    p = prog(t, 0.8, 0.6)
    if p > 0:
        x = int(-300 + p * 820 + 14 * math.sin(t * 3))
        d.rounded_rectangle((0, 1440, W, 1456), radius=8, fill=SOFT)
        stroller(d, x, 1130, 1.05)
    return img


def ic_stroller(d, cx, cy):
    stroller(d, cx - 10, cy - 20, 0.36, WHITE, NAVY)


def ic_crib(d, cx, cy):
    d.rounded_rectangle((cx - 74, cy - 50, cx + 74, cy - 36), radius=6, fill=WHITE)
    d.rounded_rectangle((cx - 74, cy + 30, cx + 74, cy + 44), radius=6, fill=WHITE)
    for i in range(6):
        x = cx - 70 + i * 28
        d.rectangle((x - 5, cy - 40, x + 5, cy + 34), fill=WHITE)
    d.rectangle((cx - 78, cy - 64, cx - 66, cy + 70), fill=WHITE)
    d.rectangle((cx + 66, cy - 64, cx + 78, cy + 70), fill=WHITE)


def ic_wear(d, cx, cy):
    d.polygon([(cx - 34, cy - 62), (cx + 34, cy - 62), (cx + 80, cy - 28), (cx + 58, cy + 4), (cx + 40, cy - 8),
               (cx + 40, cy + 40), (cx, cy + 68), (cx - 40, cy + 40), (cx - 40, cy - 8), (cx - 58, cy + 4), (cx - 80, cy - 28)], fill=WHITE)
    d.pieslice((cx - 24, cy - 86, cx + 24, cy - 38), 0, 180, fill=NAVY)


def s2(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    text(img, "もう使わない。でも…", 320, 84, WHITE, t, 0.0, black=False)
    rows = [("ベビーカー", ic_stroller), ("ベビーベッド", ic_crib), ("小さくなった服", ic_wear)]
    for i, (lab, ic) in enumerate(rows):
        q = prog(t, 0.3 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        y = 450 + i * 250
        off = int((1 - q) * (-140 if i % 2 == 0 else 140))
        d.rounded_rectangle((90 + off, y, 990 + off, y + 210), radius=105, fill=WHITE)
        d.ellipse((110 + off, y + 15, 290 + off, y + 195), fill=NAVY)
        ic(d, 200 + off, y + 105)
        d.text((340 + off, y + 105), lab, font=font(80), fill=NAVY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    text(img, "捨てられない", 1340, 140, NAVY, t, 1.4)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "次に使う日まで", 330, 100, WHITE, t, 0.0, black=False)
    text(img, "預ける", 530, 220, ORANGE, t, 0.25)
    text(img, "という選択", 730, 110, WHITE, t, 0.5)
    p = prog(t, 0.8, 0.6)
    if p > 0:
        # open box with items dropping in
        bx, by, bw, bh = 300, 1130, 480, 330
        yy = int(960 - (1 - p) * 260)
        stroller(d, 540, yy, 0.55, SKY, ORANGE)
        d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=16, fill=BOX, outline=BOXD, width=6)
        d.rectangle((bx + bw // 2 - 24, by, bx + bw // 2 + 24, by + bh), fill=(236, 206, 160))
        d.polygon([(bx, by), (bx - 90, by - 70), (bx - 60, by - 100), (bx + 40, by)], fill=BOXD)
        d.polygon([(bx + bw, by), (bx + bw + 90, by - 70), (bx + bw + 60, by - 100), (bx + bw - 40, by)], fill=BOXD)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "きれいなまま、しまえる", 320, 86, NAVY, t, 0.0)
    rows = [("冷暖房・除湿機完備", "屋内型のトランクルーム"), ("池ノ上駅から徒歩30秒", "世田谷区代沢"),
            ("24時間365日", "出し入れ自由"), ("防犯カメラ・SECOM", "ICカードキー")]
    p0 = prog(t, 0.3, 1.2)
    if p0 > 0:
        d.rounded_rectangle((146, 520, 158, 520 + int(840 * p0)), radius=6, fill=SOFT)
    for i, (a, b) in enumerate(rows):
        q = prog(t, 0.35 + i * 0.28)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 560 + i * 240
        off = int((1 - q) * 80)
        dl.ellipse((112, y - 40, 192, y + 40), fill=ORANGE)
        dl.text((152, y - 2), str(i + 1), font=font(50), fill=WHITE, anchor="mm")
        dl.text((240 + off, y - 6), a, font=font(74), fill=NAVY, anchor="lm")
        dl.text((240 + off, y + 76), b, font=font(46, False), fill=GREY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "思い出も、お部屋の広さも", 330, 78, WHITE, t, 0.0, black=False)
    text(img, "どちらも大切に", 480, 130, NAVY, t, 0.25)
    p = prog(t, 0.55, 0.4)
    if p > 0:
        d.rounded_rectangle((70, 680, 1010, 1400), radius=60, fill=NAVY)
        d.ellipse((480, 640, 600, 760), fill=CREAM)
        d.polygon([(540, 668), (572, 716), (508, 716)], fill=ORANGE)
        d.rectangle((520, 716, 560, 738), fill=ORANGE)
    text(img, "まずは内覧から", 850, 90, WHITE, t, 0.65)
    pill(img, "24時間WEB内覧予約", 1030, 78, CREAM, NAVY, t, 0.9, padx=44, pady=32)
    text(img, "DSトランクルーム代沢", 1215, 82, ORANGE, t, 1.15)
    text(img, "池ノ上駅から徒歩30秒", 1315, 50, WHITE, t, 1.35, black=False)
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
