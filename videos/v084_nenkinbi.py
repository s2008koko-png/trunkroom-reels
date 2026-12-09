"""#084 年金の支払日 — 年金は年6回・偶数月（2・4・6・8・10・12月）の15日に支払い・各支払月には前月までの2か月分（12月は10月分と11月分）・15日が土日祝ならその直前の平日。
Sources (fetched 2026-12-09):
日本年金機構 年金はいつ支払われますか。
  https://www.nenkin.go.jp/section/faq/jukyu/uketori/uketori/shiharaiduki/20140421-01.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def tile(x, y, w, h, lab, on, size=44):
    """Month tile; gold when on."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{GLD if on else WHT}" stroke="{BLK}" stroke-width="7"/>'
            + txt(x + w / 2, y + h / 2 + size * 0.36, lab, size, BLK if on else GRY))


def months(t, t0, step, y0=560, th=120, coins=False):
    """12 month tiles (6x2). Even months light up one by one from t0."""
    out = ""
    for m in range(1, 13):
        c, r = (m - 1) % 6, (m - 1) // 6
        x, y = 96 + c * 150, y0 + r * (th + 90)
        k = m // 2 - 1
        on = m % 2 == 0 and t >= t0 + k * step
        out += grp(x + 69, y + th / 2, pop(t, 0.1 + m * 0.03, 0.25), tile(x, y, 138, th, f"{m}月", on))
        if coins and m % 2 == 0:
            tk = t0 + k * step
            out += grp(x + 69, y + th + 42, pop(t, tk, 0.3), coin(x + 69, y + th + 42, 32))
    return out


def envelope(cx, cy, lab):
    """Original envelope 360x220 with a date label."""
    x, y = cx - 180, cy - 110
    return (f'<rect x="{x}" y="{y}" width="360" height="220" rx="14" fill="#F4E3C1" stroke="{BLK}" stroke-width="8"/>'
            f'<path d="M{x} {y+8} L{cx} {y+100} L{x+360} {y+8}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            + txt(cx, y + 180, lab, 54))


def d0(t, T):
    out = head(t, "年金の振込は", 88, "2か月に1回だけ", 108)
    return out + months(t, 0.35 * T, 0.28, coins=True)


def d1(t, T):
    out = head(t, "支払いは年6回", 88, "偶数月の15日", 116)
    out += months(t, 0.15 * T, 0.3, y0=545, th=105)
    n = sum(1 for k in range(6) if t >= 0.15 * T + k * 0.3)
    out += grp(540, 930, pop(t, 0.15 * T, 0.3), pill(540, 930, f"15日 × {n}回", 60, 460, PNK))
    return out


def d2(t, T):
    out = head(t, "中身は", 88, "前の2か月分", 124)
    out += grp(700, 800, pop(t, 0.2), envelope(700, 800, "12月15日"))
    for k, lab in enumerate(("10月分", "11月分")):
        t0 = 0.45 * T + k * 0.5
        p = prog(t, t0, 0.5)
        x = 120 + k * 40 + (480 - k * 40) * p * 0.0
        yy = 570 + k * 150
        c = card(x, yy, 300, 120, coin(x + 62, yy + 60, 34) + txt(x + 190, yy + 80, lab, 56))
        out += grp(x + 150, yy + 60, pop(t, t0, 0.3), c)
        if p > 0:
            ax = x + 310
            out += f'<path d="M{ax} {yy+60} L{ax+90*p:.1f} {yy+60+ (700-yy-60)*0.25*p:.1f}" stroke="{PNK}" stroke-width="14" stroke-linecap="round" fill="none"/>'
    out += grp(290, 920, pop(t, 0.45 * T + 1.1) * (1 + 0.04 * math.sin(t * 8)), pill(290, 920, "2か月分", 60, 340, PNK))
    return out


def d3(t, T):
    out = head(t, "15日が土日祝なら", 84, "直前の平日に", 116)
    days = [("12", "木"), ("13", "金"), ("14", "土"), ("15", "日"), ("16", "月")]
    hop = prog(t, 0.5 * T, 0.5)
    for k, (d, w) in enumerate(days):
        x = 105 + k * 178
        hol = w in ("土", "日")
        box = (f'<rect x="{x}" y="640" width="160" height="200" rx="16" fill="{"#FFD0DE" if hol else WHT}" stroke="{BLK}" stroke-width="7"/>'
               + txt(x + 80, 700, w, 44, PNK if hol else BLK) + txt(x + 80, 805, d, 84, GRY if hol else BLK))
        out += grp(x + 80, 740, pop(t, 0.15 + k * 0.08, 0.25), box)
    cx = 105 + 3 * 178 + 80 - 2 * 178 * hop
    cy = 905 - 120 * math.sin(math.pi * hop) if 0 < hop < 1 else 905
    out += grp(cx, cy, pop(t, 0.3), coin(cx, cy, 46))
    out += grp(cx, 590, pop(t, 0.5 * T + 0.5), pill(105 + 178 + 80, 590, "ここで振込", 44, 300, PNK))
    return out


def d4(t, T):
    out = head(t, "次の振込まで", 88, "2か月あく", 124)
    out += grp(250, 585, pop(t, 0.15), pill(250, 585, "12月15日", 46, 300))
    out += grp(830, 585, pop(t, 0.15), pill(830, 585, "2月15日", 46, 280))
    cyc = prog(t, 0.2 * T, 0.55 * T)
    left = 1 - cyc
    out += f'<rect x="110" y="660" width="860" height="120" rx="20" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    if left > 0.01:
        out += f'<rect x="114" y="664" width="{852*left:.1f}" height="112" rx="16" fill="{GLD}"/>'
    out += f'<line x1="540" y1="664" x2="540" y2="776" stroke="{BLK}" stroke-width="4" opacity="0.4"/>'
    mx = 110 + 860 * cyc
    out += f'<polygon points="{mx-22:.1f},{820} {mx+22:.1f},{820} {mx:.1f},{790}" fill="{PNK}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
    out += grp(325, 890, pop(t, 0.3), txt(325, 905, "1か月目", 46)) + grp(650, 890, pop(t, 0.3), txt(650, 905, "2か月目", 46))
    if cyc >= 1:
        out += grp(830, 905, pop(t, 0.75 * T), coin(830, 905, 50))
    return out


def d5(t, T):
    out = head(t, "年金は偶数月の15日", 84, "2か月分ずつ", 124)
    for k in range(6):
        x = 165 + k * 150
        out += grp(x, 690, pop(t, 0.25 + k * 0.1, 0.3), coin(x, 690 - 16 * abs(math.sin(t * 5 + k * 0.7)), 52) + txt(x, 800, f"{(k+1)*2}月", 40))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["年金は、毎月もらえません。", "振り込みは、2か月に1回だけ。"], cap="年金は毎月もらえない", draw=d0,
         sfx=[(0.0, "whoosh")] + [(f"f0.35+{k*0.28:.2f}", "tick") for k in range(6)]),
    dict(narr=["支払われるのは、ぐうすうの月の15日。", "1年で6回です。"], cap="2・4・6・8・10・12月", draw=d1,
         sfx=[(0.0, "whoosh")] + [(f"f0.15+{k*0.3:.2f}", "pop") for k in range(6)]),
    dict(narr=["中身は、前の月までの2か月分。", "12月15日なら、10月分と11月分です。"], cap="12月は10月分と11月分", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.45", "pop"), ("f0.45+0.5", "pop"), ("f0.45+1.1", "ding")]),
    dict(narr=["15日が土日や祝日なら、その直前の平日に振り込まれます。"], cap="休みの日は前だおし", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.5", "swish"), ("f0.5+0.5", "ding")]),
    dict(narr=["つまり、次の振り込みまで2か月あきます。", "1回の振り込みは、2か月分です。"], cap="1回で2か月分", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.2", "drop"), ("f0.75", "ding")]),
    dict(narr=["年金は、ぐうすうの月の15日に、2か月分ずつ。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), (0.45, "pop"), (0.65, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v084_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v084_nenkinbi.mp4")
