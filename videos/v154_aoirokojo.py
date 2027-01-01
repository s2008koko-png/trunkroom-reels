"""#154 青色申告特別控除 令和9年分から（75万円・65万円・10万円） — 国税庁 No.2072 / No.2070 / 適用判定フローチャート"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def sheet(x, y, w=170, h=220, lines=4, p=1.0):
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(lines):
        q = clamp(p * lines - k)
        if q > 0:
            g += f'<line x1="{x+24}" y1="{y+46+k*(h-70)/max(1,lines-1):.1f}" x2="{x+24+(w-48)*q:.1f}" y2="{y+46+k*(h-70)/max(1,lines-1):.1f}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    return g


def office(x, y):
    """Simple public office building, 340 wide x 280 tall."""
    g = f'<polygon points="{x-10},{y+90} {x+170},{y} {x+350},{y+90}" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    g += f'<rect x="{x+10}" y="{y+90}" width="320" height="190" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(4):
        g += f'<rect x="{x+40+k*76}" y="{y+112}" width="32" height="168" fill="{BLK}" opacity="{0.85 if k not in (1, 2) else 0.0}"/>'
    g += f'<rect x="{x+125}" y="{y+170}" width="90" height="110" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>'
    return g


def d0(t, T):
    out = head(t, "青色申告の控除", 90, "令和9年分から最高75万円", 74)
    out += grp(540, 585, pop(t, 0.15), pill(540, 585, "所得から引ける額", 46, 460))
    t1 = 0.55 * T
    p = prog(t, t1, 0.8)
    v = 65 + int(round(10 * p))
    shake = 8 * math.sin(t * 40) * (1 - clamp((t - t1 - 0.8) / 0.5)) if t > t1 + 0.8 else 0
    out += grp(540, 760, pop(t, 0.3), txt(540 + shake, 820, f"{v}万円", 200, PNK if p >= 1 else BLK))
    out += hbar(130, 890, 650 * prog(t, 0.3, 0.6), GLD, h=80)
    if p > 0:
        out += f'<rect x="780" y="890" width="{100*p:.1f}" height="80" rx="8" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
    return out


def d1(t, T):
    out = head(t, "青色申告とは", 96, "帳簿をつけて申告", 104)
    wr = clamp((t - 0.5) / max(1.0, 0.55 * T))
    book = (f'<rect x="110" y="580" width="250" height="330" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="360" y="580" width="250" height="330" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<line x1="360" y1="580" x2="360" y2="910" stroke="{BLU}" stroke-width="14"/>')
    out += grp(360, 745, pop(t, 0.15), book)
    px, py = 140, 640
    for k in range(8):
        q = clamp(wr * 8 - k)
        if q <= 0:
            continue
        x0, y0 = (140 if k < 4 else 390), 640 + (k % 4) * 68
        out += f'<line x1="{x0}" y1="{y0}" x2="{x0+190*q:.1f}" y2="{y0}" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/>'
        px, py = x0 + 190 * q, y0
    if t > 0.4:
        wob = 6 * math.sin(t * 22) if wr < 1 else 0
        out += (f'<g transform="translate({px:.1f},{py+wob:.1f}) rotate(35)"><polygon points="0,0 -12,-30 12,-30" fill="{BLK}"/>'
                f'<rect x="-12" y="-150" width="24" height="120" rx="6" fill="{PNK}" stroke="{BLK}" stroke-width="6"/></g>')
    out += grp(810, 660, pop(t, 0.5 * T), pill(810, 660, "事業の所得", 44, 330, BLU))
    out += grp(810, 790, pop(t, 0.5 * T + 0.3), pill(810, 790, "不動産の所得", 44, 330, GRN))
    out += grp(810, 900, pop(t, 0.5 * T + 0.6), txt(810, 915, "などがある人", 40))
    return out


def d2(t, T):
    out = head(t, "令和9年分からの", 88, "3つの段階", 124)
    out += f'<line x1="110" y1="944" x2="970" y2="944" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    cols = [(10, "10万円", "紙で申告など", BLK, 0.2), (65, "65万円", "複式簿記＋e-Tax", BLU, 0.25 * T), (75, "75万円", "＋電子帳簿など", PNK, 0.62 * T)]
    for k, (v, val, lab, col, t0) in enumerate(cols):
        x = 130 + k * 285
        h = v * 4.2 * prog(t, t0, 0.6)
        if h > 0:
            out += f'<rect x="{x}" y="{940-h:.1f}" width="250" height="{h:.1f}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="6"/>'
        out += grp(x + 125, 940 - v * 4.2 - 40, pop(t, t0 + 0.45, 0.3), txt(x + 125, 940 - v * 4.2 - 20, val, 62, col))
        out += grp(x + 125, 980, pop(t, t0 + 0.2, 0.3), txt(x + 125, 992, lab, 33))
    return out


def d3(t, T):
    out = head(t, "紙で申告すると", 92, "最高10万円に", 124)
    out += grp(205, 690, pop(t, 0.15), sheet(120, 575, 170, 230, 4, clamp((t - 0.3) / 1.2)) + txt(205, 870, "紙で出す", 44))
    t1 = 0.45 * T
    p = prog(t, t1, 0.9)
    v = 55 - int(round(45 * p))
    out += grp(660, 700, pop(t, 0.3), txt(660, 760, f"{v}万円", 180, PNK if p >= 1 else BLK))
    w = 660 - 540 * p
    out += hbar(330, 850, w * prog(t, 0.3, 0.5), GLD if p < 1 else PNK, h=80)
    if 0 < p < 1:
        out += f'<rect x="{330+w:.1f}" y="850" width="{660-w:.1f}" height="80" rx="8" fill="{PNK}" opacity="{0.8*(1-p):.2f}"/>'
    return out


def d4(t, T):
    out = head(t, "はじめる人は", 96, "3月15日までに申請", 96)
    cal = (f'<rect x="110" y="570" width="340" height="380" rx="20" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
           f'<path d="M110 670 L110 590 Q110 570 130 570 L430 570 Q450 570 450 590 L450 670 Z" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
           + txt(280, 648, "3月", 66, WHT) + txt(280, 880, "15", 190))
    out += grp(280, 760, pop(t, 0.15), cal)
    c = prog(t, 0.25 * T, 0.6)
    if c > 0:
        out += f'<circle cx="280" cy="815" r="128" fill="none" stroke="{PNK}" stroke-width="14" stroke-dasharray="{804*c:.0f} 900" transform="rotate(-90 280 815)" stroke-linecap="round"/>'
    out += grp(790, 730, pop(t, 0.3), office(620, 570))
    out += grp(790, 915, pop(t, 0.45), pill(790, 915, "税務署", 50, 240, BLU))
    T0, D = 0.45 * T, 1.2
    if t > T0:
        q = ((t - T0) % (D + 0.3)) / D
        if q <= 1:
            e = 1 - (1 - q) ** 2
            out += grp(0, 0, 1, f'<g transform="translate({420+330*e:.1f},{720-150*math.sin(math.pi*e)+60*e:.1f}) rotate({-15+30*e:.1f}) scale(0.5)">{sheet(-85, -110, 170, 220, 4)}</g>')
    return out


def d5(t, T):
    out = head(t, "令和9年分からは", 88, "電子申告がカギ", 116)
    lap = (f'<rect x="360" y="560" width="360" height="230" rx="16" fill="{BLK}"/><rect x="380" y="580" width="320" height="190" rx="6" fill="{WHT}"/>'
           f'<polygon points="320,850 760,850 720,790 360,790" fill="#CCC" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    out += grp(540, 560, 0.9 * pop(t, 0.15), lap)
    for k in range(3):
        q = clamp(((t * 1.2 + k * 0.33) % 1))
        out += f'<line x1="423" y1="{614+k*43}" x2="{423+234*q:.1f}" y2="{614+k*43}" stroke="{(PNK, BLU, GRN)[k]}" stroke-width="12" stroke-linecap="round"/>'
    for k in range(3):
        a = ((t * 0.9 + k / 3) % 1)
        out += f'<path d="M{790+a*110:.1f} {620-a*40:.1f} q 40 55 0 110" fill="none" stroke="{PNK}" stroke-width="12" stroke-linecap="round" opacity="{1-a:.2f}"/>'
        out += f'<path d="M{290-a*110:.1f} {620-a*40:.1f} q -40 55 0 110" fill="none" stroke="{PNK}" stroke-width="12" stroke-linecap="round" opacity="{1-a:.2f}"/>'
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["青色申告の控除が、令和9年分から、最高75万円に。"], cap="最高65万円→75万円", note="※令和9年分の所得税から（国税庁）", draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.55", "tick"), ("f0.55+0.8", "ding")]),
    dict(narr=["帳簿をつけて申告する人の、特典です。", "事業や不動産の所得が対象。"], cap="事業や不動産の所得", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.5", "pop"), ("f0.5+0.3", "pop")]),
    dict(narr=["複式簿記とイータックスで、最高65万円。", "決められた電子帳簿なら、75万円。"], cap="電子申告で65万円から", note="※それぞれ要件あり", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), ("f0.25", "tick"), ("f0.25+0.45", "pop"), ("f0.62", "tick"), ("f0.62+0.45", "ding")]),
    dict(narr=["紙で申告すると、最高10万円。", "いまの55万円から、下がります。"], cap="紙だと最高10万円", note="※いまの55万円＝複式簿記などの場合", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "drop"), ("f0.45+0.9", "ding")]),
    dict(narr=["はじめる人は、3月15日までに、税務署へ申請します。"], cap="承認申請書を税務署へ", note="※1月16日以後に開業→2か月以内", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.25", "tick"), ("f0.45", "swish"), ("f0.45+1.2", "ding")]),
    dict(narr=["電子申告がカギ。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v154_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v154_aoirokojo.mp4")
