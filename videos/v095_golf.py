"""#095 ゴルフ場利用税 — 都道府県税。納税義務者はゴルフ場の利用者。標準税率は1人1日につき800円、制限税率は1人1日につき1,200円
（都道府県はゴルフ場の整備状況等に応じて税率に差を設けることができる）。非課税：18歳未満・70歳以上・障害者、国体などの競技、学校の教育活動。
税収の10分の7はゴルフ場が所在する市町村に交付される。
Sources (fetched 2026-12-12):
総務省 地方税制度 ゴルフ場利用税
  https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/149767_15.html
総務省 地方税制度 ゴルフ場利用税（解説ページ）
  https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/150790_19.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

TURF, TURF2 = "#3FB65B", "#2E9447"


def green(y=880, x0=110, x1=970):
    """Rolling turf strip across the stage."""
    return (f'<path d="M{x0} {y+110} L{x0} {y+20} Q{(x0+x1)/2-200} {y-50} {(x0+x1)/2} {y} Q{(x0+x1)/2+220} {y+40} {x1} {y-10} L{x1} {y+110} Z" '
            f'fill="{TURF}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')


def flag(x, y, t, h=230):
    w = 12 * math.sin(t * 5)
    return (f'<ellipse cx="{x}" cy="{y}" rx="46" ry="14" fill="{BLK}"/>'
            f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-h}" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M{x} {y-h} Q{x+60} {y-h+10+w:.1f} {x+120} {y-h+38} Q{x+60} {y-h+52-w:.1f} {x} {y-h+78} Z" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')


def ball(x, y, r=30, rot=0.0):
    g = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    for a in (0, 2.1, 4.2):
        g += f'<circle cx="{x+r*0.45*math.cos(a+rot):.1f}" cy="{y+r*0.45*math.sin(a+rot):.1f}" r="{r*0.12:.1f}" fill="{BLK}" opacity="0.4"/>'
    return g


def office(x, y, lab, col=BLU):
    """Simple public building 200x190 with a label."""
    g = f'<rect x="{x}" y="{y+50}" width="200" height="140" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<polygon points="{x-16},{y+54} {x+100},{y} {x+216},{y+54}" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    for k in range(3):
        g += f'<rect x="{x+26+k*56}" y="{y+76}" width="36" height="46" fill="{col}" opacity="0.55"/>'
    g += f'<rect x="{x+80}" y="{y+140}" width="40" height="50" fill="{BLK}"/>'
    return g + pill(x + 100, y + 235, lab, 42, 250)


def d0(t, T):
    out = head(t, "ゴルフを1回すると", 92, "税金が800円", 124)
    out += green()
    out += flag(800, 890, t)
    tr = 0.42 * T
    p = clamp((t - 0.3) / (tr - 0.3))
    pe = 1 - (1 - p) ** 2
    bx = 170 + 630 * pe
    by = 870 - 40 * math.sin(math.pi * pe * 0.9) - 26 + (36 * clamp((p - 0.93) / 0.07))
    out += grp(bx, by, 1 - 0.6 * clamp((p - 0.93) / 0.07), ball(bx, by, 30, t * 9 * (1 - pe)), op=1.0 if p < 1 else 0.0)
    out += grp(420, 730, pop(t, tr + 0.1) * (1 + 0.03 * math.sin(t * 8)), txt(420, 790, "800円", 170, PNK))
    out += grp(420, 560, pop(t, tr + 0.3), pill(420, 575, "1人1日あたり", 44, 340))
    return out


def d1(t, T):
    out = head(t, "名前は", 88, "ゴルフ場利用税", 116)
    out += f'<path d="M110 990 L110 900 Q230 850 400 900 L400 990 Z" fill="{TURF}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    out += grp(250, 800, pop(t, 0.15), flag(250, 905, t, 250))
    out += grp(770, 760, pop(t, 0.3), office(670, 620, "都道府県"))
    for k in range(3):
        t0 = 0.4 * T + k * 0.4
        p = prog(t, t0, 0.8)
        if p > 0:
            x = 330 + 430 * p
            y = 760 - 160 * math.sin(math.pi * p)
            out += grp(x, y, 1, coin(x, y, 40), op=1 if p < 0.97 else 0)
    return out


def d2(t, T):
    out = head(t, "金額は場所でちがう", 92, "上限は1,200円", 116)
    rows = [("標準", 800, "800円", TURF, 0.1 * T), ("上限", 1200, "1,200円", PNK, 0.5 * T)]
    for k, (lab, v, val, col, t0) in enumerate(rows):
        y = 570 + k * 215
        out += grp(190, y + 20, pop(t, t0, 0.3), txt(120, y + 40, lab, 60, BLK, "start"))
        w = v * 0.46
        out += hbar(120, y + 66, w * prog(t, t0 + 0.15, 0.7), col, 90)
        out += grp(120 + w + 140, y + 111, pop(t, t0 + 0.7, 0.3), txt(120 + w + 24, y + 135, val, 68, BLK, "start"))
    out += grp(800, 590, pop(t, 0.2), pill(800, 590, "1人1日あたり", 40, 300))
    return out


def d3(t, T):
    out = head(t, "この税金が", 88, "かからない人もいる", 100)
    for k, (lab, col) in enumerate((("18歳未満", BLU), ("70歳以上", GRN), ("障害のある人", GLD))):
        t0 = 0.12 * T + k * 0.26 * T
        x = 100 + k * 300
        c = card(x, 580, 280, 400)
        c += f'<rect x="{x+4}" y="584" width="272" height="110" rx="16" fill="{col}"/>' + txt(x + 140, 660, lab, 54 if k < 2 else 42, BLK)
        out += grp(x + 140, 780, pop(t, t0), c)
        out += grp(x + 140, 840, pop(t, t0 + 0.35, 0.3) * (1 + 0.04 * math.sin(t * 8 + k)), txt(x + 140, 880, "0円", 110, PNK))
    return out


def d4(t, T):
    out = head(t, "税金の7割は", 92, "地元の市町村へ", 116)
    out += grp(220, 760, pop(t, 0.15), office(120, 600, "都道府県"))
    out += grp(820, 760, pop(t, 0.3), office(720, 600, "市町村", TURF))
    tm = 0.38 * T
    for k in range(10):
        hx, hy = 380 + (k % 5) * 62, 600 + (k // 5) * 70
        if k < 7:
            p = prog(t, tm + k * 0.16, 0.7)
            x = hx + (640 + (k % 4) * 60 - hx) * p
            y = hy + (955 + (k // 4) * 0 - hy) * p - 120 * math.sin(math.pi * p)
        else:
            x, y = hx, hy
        out += grp(x, y, pop(t, 0.3 + k * 0.05, 0.25), coin(x, y, 27))
    out += grp(540, 800, pop(t, tm + 1.6) * (1 + 0.03 * math.sin(t * 8)), txt(540, 850, "7割", 130, PNK))
    return out


def d5(t, T):
    out = head(t, "ゴルフにも", 92, "税金のルールがある", 100)
    out += f'<path d="M150 860 Q330 760 540 800 Q760 840 930 780 L930 860 Z" fill="{TURF}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    out += grp(760, 720, pop(t, 0.2), flag(760, 810, t, 220))
    by = 770 - 90 * abs(math.sin(t * 4))
    out += grp(330, by, pop(t, 0.35), ball(330, by, 34, t * 3))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["ゴルフ場でプレーすると、1人1日、800円ほどの税金がかかります。"], cap="標準は1人1日800円", note="※標準税率。金額はゴルフ場でちがう", draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.42", "drop"), ("f0.42+0.1", "ding")]),
    dict(narr=["名前は、ゴルフ場利用税。", "都道府県に納める税金です。"], cap="都道府県の税金", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.4", "tick"), ("f0.4+0.4", "tick"), ("f0.4+0.8", "tick")]),
    dict(narr=["金額はゴルフ場によってちがい、上限は、1日1200円です。"], cap="上限は1人1日1,200円", csize=60, draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.5", "tick"), ("f0.5+0.7", "ding")]),
    dict(narr=["18歳未満、70歳以上、障害のある人には、かかりません。"], cap="非課税になる人もいる", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.38", "pop"), ("f0.64", "pop"), ("f0.64+0.35", "ding")]),
    dict(narr=["集めた税金の7割は、ゴルフ場がある市町村に配られます。"], cap="7割は地元の市町村へ", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.38", "swish"), ("f0.38+1.6", "ding")]),
    dict(narr=["ゴルフにも、税金のルールがあります。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v095_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v095_golf.mp4")
