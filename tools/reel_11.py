"""Reel 11: 部屋を広く見せる3つのコツ（床に置かない・頻度で分ける・たまに使うモノは預ける）."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
MID = (40, 62, 100)
TEAL = (62, 140, 150)
GREEN = (46, 125, 90)
SKY = (190, 225, 240)
WOOD = (176, 128, 72)


def lerp(a, b, p):
    return int(a + (b - a) * p)


def plant(d, cx, by, s=1.0):
    d.polygon([(cx - 40 * s, by - 70 * s), (cx + 40 * s, by - 70 * s), (cx + 30 * s, by), (cx - 30 * s, by)], fill=ORANGE)
    d.rectangle((cx - 5 * s, by - 150 * s, cx + 5 * s, by - 70 * s), fill=GREEN)
    for dx, dy in [(-34, -150), (34, -165), (0, -205)]:
        d.ellipse((cx + (dx - 34) * s, by + (dy - 34) * s, cx + (dx + 34) * s, by + (dy + 34) * s), fill=GREEN)


def sofa(d, x, by, w, col=TEAL):
    d.rounded_rectangle((x, by - 190, x + w, by - 40), radius=30, fill=col)
    d.rounded_rectangle((x - 30, by - 130, x + 40, by - 20), radius=24, fill=col)
    d.rounded_rectangle((x + w - 40, by - 130, x + w + 30, by - 20), radius=24, fill=col)
    d.rounded_rectangle((x + 20, by - 100, x + w - 20, by - 20), radius=20, fill=(92, 170, 180))
    d.rectangle((x + 10, by - 22, x + 34, by), fill=WOOD)
    d.rectangle((x + w - 34, by - 22, x + w - 10, by), fill=WOOD)


def window(d, x, y, w, h, frame=WHITE):
    d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=frame)
    d.rectangle((x + 12, y + 12, x + w - 12, y + h - 12), fill=SKY)
    d.rectangle((x + w // 2 - 5, y + 12, x + w // 2 + 5, y + h - 12), fill=frame)


def sparkle(d, cx, cy, r, col):
    if r < 3:
        return
    k = r * 0.22
    d.polygon([(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k),
               (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], fill=col)


def arrow(d, x0, x1, y, col, w=14):
    d.line((x0, y, x1, y), fill=col, width=w)
    s = 1 if x1 > x0 else -1
    d.polygon([(x1 + s * 34, y), (x1, y - 30), (x1, y + 30)], fill=col)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "部屋を広く見せる", 350, 108, WHITE, t, 0.0)
    text(img, "3つのコツ", 560, 190, ORANGE, t, 0.3)
    # a room that grows wider
    p = prog(t, 0.8, 1.2)
    hw = lerp(230, 400, p)
    cx = 540
    d.rounded_rectangle((cx - hw, 860, cx + hw, 1440), radius=28, fill=CREAM)
    d.rectangle((cx - hw, 1300, cx + hw, 1412), fill=(236, 206, 160))
    d.rounded_rectangle((cx - hw, 1380, cx + hw, 1440), radius=28, fill=(236, 206, 160))
    window(d, cx - 110, 940, 220, 200)
    sofa(d, cx - 150, 1330, 300)
    if p > 0.6:
        plant(d, cx + hw - 80, 1330, 0.9)
    if p > 0:
        arrow(d, cx - hw - 20, cx - hw - 20 - int(50 * p), 1150, ORANGE)
        arrow(d, cx + hw + 20, cx + hw + 20 + int(50 * p), 1150, ORANGE)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    pill(img, "コツ 1", 320, 78, ORANGE, WHITE, t, 0.0)
    text(img, "床にモノを", 500, 132, NAVY, t, 0.2)
    text(img, "置かない", 670, 150, ORANGE, t, 0.4)
    # floor
    d.rectangle((0, 1400, W, 1520), fill=(236, 206, 160))
    d.line((0, 1400, W, 1400), fill=WOOD, width=8)
    sofa(d, 110, 1400, 380, NAVY)
    # clutter slides away to the right
    q = prog(t, 1.5, 0.7)
    off = int(q * 700)
    for x, w, h in [(560, 190, 170), (770, 220, 210), (640, 170, 130)]:
        y = 1400 - h if h != 130 else 1400 - 170 - 130
        if x + off < W:
            box(d, x + off, y, w, h)
    # sparkles on the clean floor
    for k, (sx, sy) in enumerate([(640, 1250), (820, 1140), (930, 1300)]):
        a = prog(t, 2.1 + k * 0.15, 0.35)
        sparkle(d, sx, sy, int(46 * a), ORANGE)
    return img


def tile(img, t, st, x, y, w, h, bg, draw):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * 80)
    d.rounded_rectangle((x, y + off, x + w, y + h + off), radius=44, fill=bg)
    draw(d, x, y + off)
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    pill(img, "コツ 2", 320, 78, NAVY, WHITE, t, 0.0)
    text(img, "使う頻度で", 500, 132, WHITE, t, 0.2)
    text(img, "分ける", 670, 150, NAVY, t, 0.4)

    def left(d, x, y):
        d.text((x + 225, y + 90), "よく使う", font=font(76), fill=NAVY, anchor="mm")
        # cup
        cx, cy = x + 135, y + 300
        d.rounded_rectangle((cx - 55, cy - 60, cx + 55, cy + 70), radius=14, fill=ORANGE)
        d.arc((cx + 35, cy - 30, cx + 95, cy + 40), 270, 90, fill=ORANGE, width=14)
        # bag
        cx, cy = x + 320, y + 310
        d.arc((cx - 40, cy - 110, cx + 40, cy - 10), 180, 360, fill=NAVY, width=12)
        d.rounded_rectangle((cx - 70, cy - 60, cx + 70, cy + 60), radius=16, fill=TEAL)
        d.text((x + 225, y + 480), "手の届く場所に", font=font(48, False), fill=GREY, anchor="mm")

    def right(d, x, y):
        d.text((x + 225, y + 90), "たまに使う", font=font(76), fill=WHITE, anchor="mm")
        # suitcase
        cx, cy = x + 135, y + 310
        d.rounded_rectangle((cx - 28, cy - 110, cx + 28, cy - 60), radius=8, outline=CREAM, width=10)
        d.rounded_rectangle((cx - 62, cy - 70, cx + 62, cy + 70), radius=16, fill=ORANGE)
        d.line((cx - 22, cy - 70, cx - 22, cy + 70), fill=NAVY, width=6)
        d.line((cx + 22, cy - 70, cx + 22, cy + 70), fill=NAVY, width=6)
        # box
        box(d, x + 250, y + 240, 150, 140)
        d.text((x + 225, y + 480), "別の場所に", font=font(48, False), fill=CREAM, anchor="mm")

    tile(img, t, 0.9, 70, 860, 450, 580, WHITE, left)
    tile(img, t, 1.4, 560, 860, 450, 580, NAVY, right)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    pill(img, "コツ 3", 310, 78, ORANGE, WHITE, t, 0.0)
    text(img, "たまに使うモノは", 470, 96, WHITE, t, 0.2)
    text(img, "預ける", 640, 170, ORANGE, t, 0.4)

    def a(d, x, y):
        cx, cy = x + 225, y + 105
        d.polygon([(cx, cy + 62), (cx - 44, cy - 4), (cx + 44, cy - 4)], fill=ORANGE)
        d.ellipse((cx - 48, cy - 62, cx + 48, cy + 34), fill=ORANGE)
        d.ellipse((cx - 18, cy - 32, cx + 18, cy + 4), fill=CREAM)
        d.text((x + 225, y + 235), "池ノ上駅から", font=font(52, False), fill=GREY, anchor="mm")
        d.text((x + 225, y + 340), "徒歩30秒", font=font(88), fill=NAVY, anchor="mm")

    def b(d, x, y):
        cx, cy = x + 225, y + 105
        d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=ORANGE)
        d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill=CREAM)
        d.line((cx, cy, cx, cy - 30), fill=NAVY, width=10)
        d.line((cx, cy, cx + 22, cy + 10), fill=NAVY, width=10)
        d.text((x + 225, y + 235), "24時間365日", font=font(52, False), fill=GREY, anchor="mm")
        d.text((x + 225, y + 340), "出し入れ自由", font=font(66), fill=NAVY, anchor="mm")

    tile(img, t, 1.3, 70, 830, 450, 430, CREAM, a)
    tile(img, t, 1.8, 560, 830, 450, 430, CREAM, b)
    text(img, "冷暖房・除湿機完備の屋内型", 1400, 62, CREAM, t, 2.4, black=False)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    # tidy wide room
    d.rounded_rectangle((90, 280, 990, 680), radius=28, fill=WHITE)
    d.rounded_rectangle((90, 590, 990, 680), radius=28, fill=(236, 206, 160))
    d.rectangle((90, 580, 990, 640), fill=(236, 206, 160))
    window(d, 430, 330, 220, 170, frame=NAVY)
    q = prog(t, 0.0, 0.5)
    if q > 0:
        sofa(d, 170, 640, 300, TEAL)
        plant(d, 860, 640, 0.9)
    for k, (sx, sy) in enumerate([(730, 380), (800, 470)]):
        sparkle(d, sx, sy, int(34 * prog(t, 0.5 + k * 0.2, 0.3)), ORANGE)
    text(img, "広い部屋で、気持ちよく。", 800, 82, NAVY, t, 0.3)
    p = prog(t, 0.6)
    if p > 0:
        d.rounded_rectangle((80, 900, 1000, 1510), radius=60, fill=NAVY)
    text(img, "まずは内覧から", 1010, 88, WHITE, t, 0.7)
    pill(img, "24時間WEB内覧予約", 1190, 72, ORANGE, WHITE, t, 0.9, padx=40)
    text(img, "DSトランクルーム代沢", 1390, 78, CREAM, t, 1.15)
    return img


M.SCENES = [(s1, 3.0), (s2, 3.2), (s3, 3.6), (s4, 5.6), (s5, 3.8)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        ims += [s1(1.2).convert("RGB").resize((360, 640)), s2(1.4).convert("RGB").resize((360, 640))]
        s = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
