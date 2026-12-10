"""Reel 13: 来客用の布団（押し入れを占領・使うのは年に数回・使わない間は預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
MID = (40, 62, 100)
WOOD = (196, 150, 98)
WOODD = (150, 108, 64)
PINK = (244, 178, 170)
BLUE = (150, 190, 225)
YEL = (255, 205, 90)
MINT = (170, 215, 195)


def futon(d, x, y, w, h, col, edge=None):
    """A folded futon: rounded slab with a fold line and stitch dots."""
    edge = edge or tuple(max(0, c - 45) for c in col)
    d.rounded_rectangle((x, y, x + w, y + h), radius=h // 2, fill=col, outline=edge, width=6)
    d.line((x + h // 2, y + h // 2, x + w - h // 3, y + h // 2), fill=edge, width=5)
    for k in range(1, 4):
        cx = x + w * k // 4
        d.ellipse((cx - 6, y + h // 4 - 6, cx + 6, y + h // 4 + 6), fill=edge)


def pillow(d, cx, cy, w, h, col=WHITE):
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), radius=h // 2, fill=col, outline=(200, 200, 205), width=5)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "来客用の布団、", 330, 110, WHITE, t, 0.0)
    text(img, "押し入れを", 490, 130, WHITE, t, 0.3)
    text(img, "占領していませんか？", 650, 96, ORANGE, t, 0.6)
    # oshiire (closet) frame with shelf, stuffed with futons
    p = prog(t, 0.5, 0.5)
    if p > 0:
        x0, y0, x1, y1 = 170, 800, 910, 1480
        d.rounded_rectangle((x0 - 26, y0 - 26, x1 + 26, y1 + 26), radius=18, fill=WOODD)
        d.rectangle((x0, y0, x1, y1), fill=CREAM)
        d.rectangle((x0, 1130, x1, 1156), fill=WOOD)
        cols = [PINK, BLUE, MINT, YEL, PINK, BLUE]
        # upper shelf: 3 futons, lower: 3 futons, dropping in one by one
        slots = [(1040, 0), (955, 1), (870, 2), (1380, 3), (1290, 4), (1200, 5)]
        for yy, k in slots:
            q = prog(t, 0.9 + k * 0.22, 0.35)
            if q > 0:
                w = int((x1 - x0 - 60) * (0.9 + 0.1 * ((k * 7) % 3) / 2))
                futon(d, x0 + 30 + int((1 - q) * 60), yy, w, 84, cols[k])
        # sliding door (fusuma) half open on the left
        d.rectangle((x0, y0, x0 + 150, y1), fill=(235, 226, 205), outline=WOODD, width=6)
        d.ellipse((x0 + 108, 1120, x0 + 136, 1148), fill=WOODD)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "でも、使うのは…", 330, 84, NAVY, t, 0.0, black=False)
    text(img, "年に数回", 520, 210, ORANGE, t, 0.3)
    text(img, "だけ。", 720, 130, NAVY, t, 0.6)
    # 12 month tiles (3 rows x 4), only a few light up
    used = {0: 1.5, 7: 1.8, 11: 2.1}
    for k in range(12):
        q = prog(t, 0.8 + k * 0.05, 0.3)
        if q <= 0:
            continue
        r, c = divmod(k, 4)
        x, y = 110 + c * 220, 880 + r * 210
        on = k in used and t >= used[k]
        s = int(180 * q)
        ox = x + (180 - s) // 2
        d.rounded_rectangle((ox, y + (180 - s) // 2, ox + s, y + (180 - s) // 2 + s), radius=30,
                            fill=ORANGE if on else WHITE, outline=NAVY if not on else ORANGE, width=5)
        if q > 0.9:
            d.text((x + 90, y + 90), f"{k + 1}月", font=font(64), fill=WHITE if on else (170, 176, 190), anchor="mm")
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "使わない間は", 340, 96, WHITE, t, 0.0)
    text(img, "預ける。", 520, 190, NAVY, t, 0.3)
    # left: futon stack moves right into a storage unit; left side becomes empty
    p = prog(t, 0.9, 1.2)
    # storage unit (right)
    ux, uy, uw, uh = 590, 800, 400, 520
    d.rounded_rectangle((ux, uy, ux + uw, uy + uh), radius=30, fill=NAVY)
    d.rounded_rectangle((ux + 30, uy + 30, ux + uw - 30, uy + uh - 30), radius=16, fill=MID)
    for k in range(6):
        yy = uy + 60 + k * 72
        d.line((ux + 50, yy, ux + uw - 50, yy), fill=NAVY, width=6)
    # closet (left), emptying
    cx0, cy0, cx1, cy1 = 90, 800, 490, 1320
    d.rounded_rectangle((cx0, cy0, cx1, cy1), radius=24, fill=CREAM, outline=WOODD, width=14)
    d.rectangle((cx0 + 7, 1050, cx1 - 7, 1070), fill=WOOD)
    # moving futons
    for k, col in enumerate([PINK, BLUE, MINT]):
        q = prog(t, 0.9 + k * 0.35, 0.7)
        sx, sy = cx0 + 40, 1220 - k * 0  # start lower shelf stacked
        sy = 1230 - k * 78 if k < 1 else (960 - (k - 1) * 0 if k == 1 else 1152)
        sy = [1230, 1152, 968][k]
        ex, ey = ux + 60, uy + uh - 130 - k * 92
        x = sx + (ex - sx) * q
        y = sy + (ey - sy) * q - math.sin(q * math.pi) * 120
        futon(d, int(x), int(y), 300, 72, col)
    # arrow
    a = prog(t, 0.7, 0.4)
    if a > 0:
        d.polygon([(510, 1030), (570, 1060), (510, 1090)], fill=WHITE)
    q = prog(t, 2.3)
    pill(img, "押し入れ、すっきり", 1430, 84, WHITE, NAVY, t, 2.3, padx=56, pady=30)
    return img


def chip(img, t, st, cy, icon, a, b):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * 120)
    d.rounded_rectangle((80 + off, cy - 125, 1000 + off, cy + 125), radius=125, fill=WHITE)
    cx = 205 + off
    d.ellipse((cx - 95, cy - 95, cx + 95, cy + 95), fill=ORANGE)
    icon(d, cx, cy)
    d.text((340 + off, cy - 36), a, font=font(74), fill=NAVY, anchor="lm")
    d.text((342 + off, cy + 52), b, font=font(46, False), fill=GREY, anchor="lm")
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    text(img, "布団も預けやすい", 330, 84, WHITE, t, 0.0, black=False)
    text(img, "屋内型", 480, 150, ORANGE, t, 0.25)

    def i_air(d, cx, cy):
        d.rounded_rectangle((cx - 58, cy - 44, cx + 58, cy - 4), radius=10, fill=WHITE)
        d.line((cx - 40, cy - 16, cx + 40, cy - 16), fill=ORANGE, width=6)
        for dx in (-34, 0, 34):
            d.line((cx + dx, cy + 14, cx + dx - 8, cy + 52), fill=WHITE, width=8)

    def i_drop(d, cx, cy):
        d.polygon([(cx, cy - 58), (cx - 40, cy + 8), (cx + 40, cy + 8)], fill=WHITE)
        d.ellipse((cx - 42, cy - 22, cx + 42, cy + 58), fill=WHITE)
        d.line((cx - 50, cy + 56, cx + 50, cy - 50), fill=NAVY, width=12)

    def i_pin(d, cx, cy):
        d.polygon([(cx, cy + 66), (cx - 44, cy), (cx + 44, cy)], fill=WHITE)
        d.ellipse((cx - 50, cy - 62, cx + 50, cy + 36), fill=WHITE)
        d.ellipse((cx - 18, cy - 30, cx + 18, cy + 6), fill=ORANGE)

    chip(img, t, 0.6, 760, i_air, "冷暖房 完備", "一年を通して空調")
    chip(img, t, 1.1, 1050, i_drop, "除湿機 完備", "湿気が気になる季節も")
    chip(img, t, 1.6, 1340, i_pin, "駅から徒歩30秒", "池ノ上駅すぐ・世田谷区代沢")
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    # navy top band with a made-up futon + pillow
    p = prog(t, 0.0, 0.4)
    if p > 0:
        d.rounded_rectangle((70, 270, 1010, 760), radius=56, fill=NAVY)
        q = prog(t, 0.3, 0.5)
        if q > 0:
            w = int(620 * q)
            d.rounded_rectangle((230, 600, 230 + max(80, w), 700), radius=40, fill=BLUE, outline=(105, 145, 180), width=6)
            pillow(d, 320, 585, 150, 70)
    text(img, "来客の前に、サッと", 380, 80, WHITE, t, 0.3)
    text(img, "取り出せる", 490, 96, ORANGE, t, 0.5)
    text(img, "まずは内覧から", 900, 92, NAVY, t, 0.8)
    pill(img, "24時間WEB内覧予約", 1090, 76, ORANGE, WHITE, t, 1.0, padx=44, pady=32)
    text(img, "DSトランクルーム代沢", 1300, 84, NAVY, t, 1.25)
    text(img, "池ノ上駅から徒歩30秒", 1420, 54, GREY, t, 1.45, black=False)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.2), (s3, 3.8), (s4, 4.2), (s5, 3.8)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        ims += [s1(1.5).convert("RGB").resize((360, 640)), s3(1.6).convert("RGB").resize((360, 640))]
        s = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
