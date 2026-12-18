"""Reel 21: レコード・CD（集めたコレクションは、手放さずに預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)
DISC = (16, 22, 34)


def record(img, cx, cy, r, ang, label=ORANGE):
    d = ImageDraw.Draw(img)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=DISC)
    for k in range(5):
        rr = int(r * (0.9 - k * 0.11))
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(52, 62, 82), width=3)
    for a0 in (ang, ang + 180):
        d.pieslice((cx - r + 8, cy - r + 8, cx + r - 8, cy + r - 8), a0 - 9, a0 + 9, fill=(44, 54, 74))
    lr = int(r * 0.36)
    d.ellipse((cx - lr, cy - lr, cx + lr, cy + lr), fill=label)
    a = math.radians(ang)
    d.line((cx + int(lr * 0.35 * math.cos(a)), cy + int(lr * 0.35 * math.sin(a)),
            cx + int(lr * 0.85 * math.cos(a)), cy + int(lr * 0.85 * math.sin(a))), fill=WHITE, width=8)
    d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=CREAM)


def s1(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    p = prog(t, 0.1, 0.7)
    if p > 0:
        cy = int(1140 + (1 - p) * 900)
        d.ellipse((540 - 345, cy - 345, 540 + 345, cy + 345), fill=SOFT)
        record(img, 540, cy, 300, t * 200)
    text(img, "集めたレコード・CD、", 340, 88, NAVY, t, 0.0)
    text(img, "置き場所に", 500, 110, NAVY, t, 0.3, black=False)
    text(img, "困っていませんか？", 670, 108, ORANGE, t, 0.55)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "コレクションは", 340, 100, WHITE, t, 0.0, black=False)
    text(img, "増える一方", 520, 170, ORANGE, t, 0.25)
    # shelf
    d.rounded_rectangle((120, 760, 960, 1320), radius=20, outline=CREAM, width=14)
    d.rectangle((120, 1030, 960, 1044), fill=CREAM)
    cols = [CREAM, ORANGE, SOFT, WHITE, BOX, ORANGE, CREAM, SOFT]
    n = 0
    for row in range(2):
        x = 148
        i = 0
        while x < 920:
            w = 34 + (i * 7 + row * 5) % 22
            if x + w > 934:
                break
            q = prog(t, 0.5 + n * 0.035, 0.25)
            if q > 0:
                y1 = 1022 + row * 284
                h = int((216 + (i * 13) % 26) * q)
                d.rectangle((x, y1 - h, x + w, y1), fill=cols[(i + row * 3) % len(cols)])
            x += w + 8
            i += 1
            n += 1
    # overflow: records leaning outside the shelf
    for k, (x0, st) in enumerate([(40, 1.75), (980, 1.95)]):
        q = prog(t, st, 0.35)
        if q > 0:
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            dl = ImageDraw.Draw(layer)
            dl.rounded_rectangle((x0, 1110, x0 + 60, 1330), radius=6, fill=cols[k + 1])
            layer = layer.rotate(-12 if k == 0 else 12, center=(x0 + 30, 1330))
            layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
            img.alpha_composite(layer)
    pill(img, "棚はもういっぱい", 1432, 72, WHITE, NAVY, t, 2.1)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    text(img, "好きで集めたモノだから", 340, 76, WHITE, t, 0.0, black=False)
    text(img, "手放さずに", 510, 130, NAVY, t, 0.25)
    text(img, "預ける", 730, 230, WHITE, t, 0.5)
    d = ImageDraw.Draw(img)
    # sleeves dropping into a crate
    sl = [(330, SOFT, 0.9), (430, NAVY, 1.05), (530, CREAM, 1.2), (630, NAVY2, 1.35)]
    for x, c, st in sl:
        q = prog(t, st, 0.4)
        if q > 0:
            y = int(1090 - (1 - q) * 800)
            d.rounded_rectangle((x, y, x + 150, y + 260), radius=8, fill=c, outline=WHITE, width=4)
    q = prog(t, 0.75, 0.3)
    if q > 0:
        d.rounded_rectangle((250, 1230, 830, 1490), radius=22, fill=BOX, outline=BOXD, width=8)
        for yy in (1300, 1370, 1440):
            d.line((262, yy, 818, yy), fill=BOXD, width=5)
        d.rounded_rectangle((460, 1262, 620, 1296), radius=17, fill=BOXD)
    return img


def tick(d, cx, cy):
    d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=ORANGE)
    d.line((cx - 24, cy + 2, cx - 6, cy + 22, cx + 26, cy - 20), fill=WHITE, width=12, joint="curve")


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "大切なモノに、うれしい環境", 330, 74, NAVY, t, 0.0)
    rows = [("冷暖房・除湿機完備", "屋内型で保管"), ("防犯カメラ・SECOM導入", "ICカードキーで入室"),
            ("池ノ上駅から徒歩30秒", "世田谷区代沢"), ("24時間365日", "出し入れ自由")]
    p = prog(t, 0.2, 1.3)
    if p > 0:
        d.rounded_rectangle((143, 540, 157, 540 + int(750 * p)), radius=7, fill=SOFT)
    for i, (a, b) in enumerate(rows):
        q = prog(t, 0.3 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 540 + i * 250
        off = int((1 - q) * 100)
        tick(dl, 150, y)
        dl.text((240 + off, y - 22), a, font=font(66), fill=NAVY, anchor="lm")
        dl.text((240 + off, y + 62), b, font=font(48, False), fill=GREY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "聴きたくなったら、すぐ取りに", 340, 68, WHITE, t, 0.0, black=False)
    text(img, "まずは内覧から", 500, 124, ORANGE, t, 0.25)
    p = prog(t, 0.55, 0.4)
    if p > 0:
        record(img, 850, 720, 130, t * 200)
        d.rounded_rectangle((70, 720, 1010, 1420), radius=60, fill=CREAM)
    pill(img, "24時間WEB内覧予約", 900, 78, ORANGE, WHITE, t, 0.8, padx=44, pady=32)
    text(img, "DSトランクルーム代沢", 1130, 84, NAVY, t, 1.1)
    text(img, "池ノ上駅から徒歩30秒", 1270, 54, ORANGE, t, 1.3)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.6), (s3, 3.4), (s4, 4.0), (s5, 4.0)]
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
