"""#153 生前贈与の足し戻し（生前贈与加算）3年→7年 — 国税庁 No.4161（令和8年4月1日現在法令等）"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

NOTE = "※暦年課税の贈与の場合"


def gift(cx, cy, s=1.0, col=PNK, rot=0.0):
    g = (f'<rect x="{cx-56}" y="{cy-30}" width="112" height="84" rx="8" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
         f'<rect x="{cx-66}" y="{cy-54}" width="132" height="32" rx="8" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
         f'<rect x="{cx-11}" y="{cy-54}" width="22" height="108" fill="{GLD}" stroke="{BLK}" stroke-width="4"/>'
         f'<circle cx="{cx-20}" cy="{cy-68}" r="16" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>'
         f'<circle cx="{cx+20}" cy="{cy-68}" r="16" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>')
    return grp(cx, cy, s, g, rot=rot)


def d0(t, T):
    out = head(t, "亡くなる前の贈与は", 80, "相続税の対象に", 110)
    out += grp(300, 590, pop(t, 0.15), pill(300, 590, "足し戻す期間", 46, 380))
    t1 = 0.55 * T
    p = prog(t, t1, 0.8)
    yr = 3 + int(round(4 * p))
    shake = 8 * math.sin(t * 40) * (1 - clamp((t - t1 - 0.8) / 0.5)) if t > t1 + 0.8 else 0
    out += grp(300, 790, pop(t, 0.3), txt(300 + shake, 850, f"{yr}年", 210, PNK if p >= 1 else BLK))
    out += grp(300, 950, pop(t, t1 + 0.9), txt(300, 968, "3年 → 7年", 56))
    box = card(600, 560, 380, 420, txt(790, 632, "相続財産", 56))
    out += grp(790, 770, pop(t, 0.2), box)
    D = 1.1
    if t > 0.5:
        q = ((t - 0.5) % D) / D
        e = 1 - (1 - q) ** 2
        out += gift(470 + 320 * e, 820 - 130 * math.sin(math.pi * e) + 40 * e, 0.8, rot=-20 + 20 * e)
    n = min(3, int(max(0, t - 0.5) / D))
    for k in range(n):
        out += gift(690 + k * 100, 900 - (k % 2) * 6, 0.62, col=(PNK, BLU, GRN)[k])
    return out


def d1(t, T):
    out = head(t, "さかのぼって", 92, "相続財産に足す", 110)
    out += f'<line x1="120" y1="850" x2="960" y2="850" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += grp(860, 850, pop(t, 0.15), f'<circle cx="860" cy="850" r="24" fill="{PNK}" stroke="{BLK}" stroke-width="7"/>')
    out += grp(810, 955, pop(t, 0.25), pill(810, 955, "亡くなった日", 40, 300, PNK))
    t1 = 0.3 * T
    a = prog(t, t1, 0.8)
    if a > 0:
        x2 = 620 - 440 * a
        out += f'<line x1="620" y1="893" x2="{x2:.1f}" y2="893" stroke="{PNK}" stroke-width="14" stroke-linecap="round"/>'
        out += f'<polygon points="{x2-26:.1f},893 {x2+6:.1f},871 {x2+6:.1f},915" fill="{PNK}"/>'
    out += grp(800, 650, pop(t, 0.2), card(650, 560, 310, 200, txt(805, 632, "相続財産", 50)))
    t2 = 0.55 * T
    for k, (x, col) in enumerate(((240, BLU), (400, GRN), (560, PNK))):
        s = 0.7 * pop(t, 0.3 + k * 0.15)
        m = prog(t, t2 + (2 - k) * 0.3, 0.6)
        gx = x + (720 + k * 75 - x) * m
        gy = 790 - (790 - 712) * m - 110 * math.sin(math.pi * m)
        out += gift(gx, gy, s * (1 - 0.3 * m), col)
    return out


def d2(t, T):
    out = head(t, "令和9年から少しずつ", 82, "のびていく", 124)
    t0s = (0.15, 0.3 * T, 0.62 * T)
    rows = [("令和8年までの相続", 3.0, "3年", BLK), ("令和9年〜12年の相続", None, "令和6年1月1日〜", PNK), ("令和13年からの相続", 7.0, "7年", RED)]
    for k, (lab, v, val, col) in enumerate(rows):
        y, t0 = 545 + k * 152, t0s[k]
        out += grp(300, y + 28, pop(t, t0, 0.3), txt(110, y + 42, lab, 44, BLK, "start"))
        if v is None:
            v = 3.0 + 3.6 * prog(t, t0 + 0.5, max(1.0, 0.6 * T))
            w = v * 68 * prog(t, t0 + 0.1, 0.4)
        else:
            w = v * 68 * prog(t, t0 + 0.1, 0.6)
        out += hbar(110, y + 60, w, col)
        out += grp(110 + v * 68 + 80, y + 91, pop(t, t0 + 0.5, 0.3), txt(110 + v * 68 + 22, y + 110, val, 48, BLK, "start"))
    return out


def d3(t, T):
    out = head(t, "のびた4年分は", 88, "100万円まで足さない", 88)
    t1 = 0.4 * T
    cut = prog(t, t1, 0.6)
    for k in range(7):
        x = 110 + k * 124
        s = pop(t, 0.1 + k * 0.08, 0.3)
        left = k < 4
        b = f'<rect x="{x}" y="650" width="108" height="120" rx="12" fill="{BLU if left else PNK}" stroke="{BLK}" stroke-width="7"/>'
        if left and cut > 0:
            b += f'<rect x="{x+4}" y="654" width="100" height="{44*cut:.1f}" rx="8" fill="{WHT}"/>'
        out += grp(x + 54, 710, s, b)
    out += grp(350, 610, pop(t, 0.5), txt(350, 624, "のびた4年分", 48, BLU))
    out += grp(790, 610, pop(t, 0.6), txt(790, 624, "直前の3年", 48, PNK2))
    out += grp(790, 820, pop(t, 0.8), txt(790, 836, "ぜんぶ足す", 46))
    out += grp(350, 820, pop(t, t1 + 0.3), txt(350, 836, "合計から引く", 46))
    return out + grp(540, 935, pop(t, t1 + 0.5) * (1 + 0.03 * math.sin(t * 8)), pill(540, 935, "合計100万円までは足さない", 50, 760, BLK, YEL))


def d4(t, T):
    out = head(t, "払った贈与税は", 88, "相続税から引く", 112)
    t1, t2 = 0.3 * T, 0.6 * T
    out += grp(210, 600, pop(t, 0.15), txt(120, 616, "相続税", 56, BLK, "start"))
    drop = prog(t, t2, 0.7)
    out += hbar(120, 650, 840 * prog(t, 0.2, 0.6) if t < t1 else 600, BLK, h=100)
    if t >= t1:
        m = prog(t, t1, 0.4)
        y = 650 + 260 * drop
        out += grp(840, y + 50, 1, f'<rect x="720" y="{y:.1f}" width="240" height="100" rx="8" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>', rot=14 * drop, op=m * (1 - 0.75 * drop))
        out += grp(790, 800, pop(t, t1 + 0.2, 0.3), pill(790, 810 + 110 * drop, "払った贈与税", 44, 340, PNK))
    out += grp(420, 850, pop(t, t2 + 0.5), pill(390, 850, "残りを納める", 50, 400, GRN))
    return out


def d5(t, T):
    out = head(t, "生前贈与の足し戻し", 84, "3年から7年へ", 124)
    for k, (cx, col) in enumerate(((270, BLU), (540, PNK), (810, GRN))):
        out += gift(cx, 720 - 40 * abs(math.sin(t * 5 + k * 0.9)), 1.25 * pop(t, 0.2 + k * 0.15), col)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["亡くなる前の贈与は、相続税の計算に、足し戻されます。", "その期間が、3年から7年に。"], cap="足し戻しが3年→7年へ", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), (0.5, "swish"), ("f0.55", "drop"), ("f0.55+0.8", "ding")]),
    dict(narr=["亡くなった日からさかのぼって、贈与のぶんを足して計算します。"], cap="さかのぼって足す", note="※相続などで財産をもらった人が対象", draw=d1,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.3", "swish"), ("f0.55", "pop"), ("f0.55+0.3", "pop"), ("f0.55+0.6", "pop")]),
    dict(narr=["令和9年からの相続は、令和6年からの贈与が対象。", "令和13年から、まる7年です。"], cap="令和13年から7年に", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "tick"), ("f0.3", "tick"), ("f0.62", "tick"), ("f0.62+0.6", "ding")]),
    dict(narr=["のびた4年分は、合計100万円までは、足しません。"], cap="4年分は100万円を引く", draw=d3,
         sfx=[(0.0, "whoosh")] + [(0.1 + k * 0.08, "tick") for k in range(0, 7, 2)] + [("f0.4", "drop"), ("f0.4+0.5", "ding")]),
    dict(narr=["払っていた贈与税は、相続税から引きます。"], cap="贈与税額控除", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.3", "pop"), ("f0.6", "drop"), ("f0.6+0.5", "ding")]),
    dict(narr=["足し戻しは、3年から7年へ。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v153_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v153_seizenzoyo.mp4")
