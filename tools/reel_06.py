"""Reel 06: スーツケースの置き場所（使わない間は預ける）."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
TEAL = (70, 110, 170)
PALE = (255, 200, 150)


def case(d, cx, by, s, col, band=WHITE):
    """suitcase standing on its wheels; by = floor y, s = body height."""
    w = s * 0.66
    x0, x1 = cx - w / 2, cx + w / 2
    y1 = by - s * 0.07
    y0 = y1 - s
    lw = max(4, int(s * 0.035))
    d.line((cx - w * 0.2, y0, cx - w * 0.2, y0 - s * 0.26), fill=GREY, width=lw)
    d.line((cx + w * 0.2, y0, cx + w * 0.2, y0 - s * 0.26), fill=GREY, width=lw)
    d.rounded_rectangle((cx - w * 0.27, y0 - s * 0.3, cx + w * 0.27, y0 - s * 0.22), radius=lw, fill=GREY)
    d.rounded_rectangle((x0, y0, x1, y1), radius=int(s * 0.09), fill=col)
    for k in (-0.25, 0, 0.25):
        d.rounded_rectangle((cx + w * k - lw * 0.7, y0 + s * 0.1, cx + w * k + lw * 0.7, y1 - s * 0.1), radius=lw, fill=band)
    r = s * 0.06
    for k in (-0.3, 0.3):
        d.ellipse((cx + w * k - r, by - 2 * r, cx + w * k + r, by), fill=GREY)


def card(img, t, st, y0, y1, fill, draw, dx=0):
    p = prog(t, st)
    if p <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - p) * 120) + 0
    d.rounded_rectangle((80 + dx * (1 - p), y0 + off, 1000 + dx * (1 - p), y1 + off), radius=50, fill=fill)
    draw(d, off)
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
    img.alpha_composite(layer)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "スーツケース、", 360, 128, WHITE, t, 0.0)
    text(img, "置き場所に", 540, 128, WHITE, t, 0.25)
    text(img, "困っていませんか？", 710, 104, ORANGE, t, 0.5)
    # room corner with big suitcases
    d.rectangle((0, 1440, W, 1520), fill=CREAM)
    for i, (cx, s, c) in enumerate([(240, 400, ORANGE), (540, 450, CREAM), (830, 340, PALE)]):
        p = prog(t, 0.8 + i * 0.25, 0.5)
        if p > 0:
            wob = math.sin(t * 4 + i) * 6
            case(d, cx + wob, 1440 + int((1 - p) * 600), s, c,
                 band=NAVY if c != ORANGE else WHITE)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    pill(img, "出番の少ないスーツケース", 330, 66, NAVY, WHITE, t, 0.0)
    text(img, "使わないあいだは", 500, 100, NAVY, t, 0.25)
    text(img, "預けましょう", 660, 132, ORANGE, t, 0.5)
    # storage unit with door
    x0, y0, x1, y1 = 470, 850, 960, 1450
    d.rounded_rectangle((x0, y0, x1, y1), radius=26, fill=NAVY)
    d.rounded_rectangle((x0 + 30, y0 + 30, x1 - 30, y1), radius=10, fill=(40, 62, 100))
    for k in range(1, 6):
        yy = y0 + 30 + k * 95
        d.line((x0 + 30, yy, x1 - 30, yy), fill=NAVY, width=6)
    d.rectangle((60, y1, W - 60, y1 + 14), fill=NAVY)
    q = prog(t, 0.9, 1.4)
    cx = 190 + q * 520
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    case(ImageDraw.Draw(layer), cx, y1, 380, ORANGE)
    img.alpha_composite(layer)
    if q < 0.85:
        for k in range(3):
            xx = cx - 170 - k * 50
            d.line((xx, y1 - 120 - k * 60, xx - 60, y1 - 120 - k * 60), fill=PALE, width=10)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    text(img, "大切な旅の相棒を", 330, 88, NAVY, t, 0.0, black=False)
    text(img, "屋内型で保管", 470, 128, WHITE, t, 0.2)

    def c1(d, off):
        y = 640 + off
        cx, cy = 230, y + 140
        d.ellipse((cx - 95, cy - 95, cx + 95, cy + 95), fill=NAVY)
        for i in range(3):
            yy = cy - 38 + i * 38
            d.arc((cx - 62, yy - 20, cx - 4, yy + 20), 180, 360, fill=WHITE, width=10)
            d.arc((cx - 4, yy - 20, cx + 54, yy + 20), 0, 180, fill=WHITE, width=10)
        d.text((370, y + 95), "冷暖房", font=font(96), fill=NAVY, anchor="lm")
        d.text((370, y + 200), "完備", font=font(60, False), fill=GREY, anchor="lm")

    def c2(d, off):
        y = 960 + off
        cx, cy = 230, y + 140
        d.ellipse((cx - 95, cy - 95, cx + 95, cy + 95), fill=NAVY)
        d.polygon([(cx, cy - 62), (cx - 40, cy + 5), (cx + 40, cy + 5)], fill=WHITE)
        d.ellipse((cx - 42, cy - 22, cx + 42, cy + 58), fill=WHITE)
        d.text((370, y + 95), "除湿機", font=font(96), fill=NAVY, anchor="lm")
        d.text((370, y + 200), "完備", font=font(60, False), fill=GREY, anchor="lm")

    card(img, t, 0.6, 640, 920, CREAM, c1, dx=-200)
    card(img, t, 1.0, 960, 1240, CREAM, c2, dx=200)
    pill(img, "DSトランクルーム代沢", 1400, 66, NAVY, WHITE, t, 1.5)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "旅行の前にサッと", 330, 100, NAVY, t, 0.0)
    text(img, "池ノ上駅から徒歩", 520, 84, NAVY, t, 0.25, black=False)
    p = prog(t, 0.5, 0.6)
    if p > 0:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        a = int(255 * p)
        dl.text((440, 760), str(max(1, int(round(30 * p)))), font=font(330), fill=ORANGE + (a,), anchor="mm")
        dl.text((770, 810), "秒", font=font(160), fill=ORANGE + (a,), anchor="mm")
        img.alpha_composite(layer)
    q = prog(t, 1.2)
    if q > 0:
        d.rounded_rectangle((80, 1010, 1000, 1470), radius=230, fill=NAVY)
        cx, cy = 260, 1240
        d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=CREAM)
        d.ellipse((cx - 120, cy - 120, cx + 120, cy + 120), outline=NAVY, width=14)
        a = t * 2.5
        d.line((cx, cy, cx + 85 * math.sin(a), cy - 85 * math.cos(a)), fill=ORANGE, width=14)
        d.line((cx, cy, cx + 55 * math.sin(a / 12), cy - 55 * math.cos(a / 12)), fill=NAVY, width=16)
    text(img, "24時間365日", 1180, 76, WHITE, t, 1.3, cx=705)
    text(img, "出し入れ自由", 1300, 80, ORANGE, t, 1.5, cx=705)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "お部屋は広く、", 350, 108, WHITE, t, 0.0)
    text(img, "旅は身軽に。", 510, 132, ORANGE, t, 0.25)
    q = prog(t, 0.5)
    if q > 0:
        d.rectangle((330, 930, 750, 940), fill=CREAM)
        case(d, 460, 930, int(250 * q), ORANGE)
        case(d, 640, 930, int(200 * q), CREAM, band=NAVY)
    p = prog(t, 0.9)
    if p > 0:
        d.rounded_rectangle((80, 1030, 1000, 1500), radius=44, fill=CREAM)
    text(img, "まずは内覧から", 1120, 84, NAVY, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1270, 70, ORANGE, WHITE, t, 1.15, padx=40)
    text(img, "DSトランクルーム代沢", 1415, 76, NAVY, t, 1.4)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.8), (s3, 3.8), (s4, 4.2), (s5, 4.0)]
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
