"""#070 死亡保険金と税金 — 相続人が受け取る死亡保険金は「500万円×法定相続人の数」まで相続税がかからない。
Sources (fetched 2026-12-04, 令和8年4月1日現在法令等):
国税庁 No.4114 相続税の課税対象になる死亡保険金 https://www.nta.go.jp/taxes/shiraberu/taxanswer/sozoku/4114.htm
国税庁 No.1750 死亡保険金を受け取ったとき https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1750.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

PUR = "#8E5BD9"   # 相続税 monster


def umbrella(cx, cy, s=1.0):
    """Open umbrella, canopy ~420px wide, top at cy-150."""
    g = (f'<line x1="{cx}" y1="{cy-10}" x2="{cx}" y2="{cy+110}" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>'
         f'<path d="M{cx} {cy+110} q0 34 -32 34 q-30 0 -30 -30" fill="none" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>'
         f'<path d="M{cx-210} {cy} Q{cx-200} {cy-150} {cx} {cy-158} Q{cx+200} {cy-150} {cx+210} {cy} '
         f'Q{cx+175} {cy-34} {cx+140} {cy} Q{cx+105} {cy-34} {cx+70} {cy} Q{cx+35} {cy-34} {cx} {cy} '
         f'Q{cx-35} {cy-34} {cx-70} {cy} Q{cx-105} {cy-34} {cx-140} {cy} Q{cx-175} {cy-34} {cx-210} {cy} Z" '
         f'fill="{PNK}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-164}" r="12" fill="{BLK}"/>')
    return grp(cx, cy, s, g)


def person(cx, cy, col, lab=""):
    """Simple person: round head + shoulders, ~150 wide, 210 tall, centred on (cx, cy)."""
    g = (f'<path d="M{cx-75} {cy+105} L{cx-75} {cy+40} Q{cx-75} {cy-10} {cx} {cy-10} Q{cx+75} {cy-10} {cx+75} {cy+40} L{cx+75} {cy+105} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-55}" r="50" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-17}" cy="{cy-58}" r="6" fill="{BLK}"/><circle cx="{cx+17}" cy="{cy-58}" r="6" fill="{BLK}"/>')
    return g + (txt(cx, cy + 78, lab, 50, WHT) if lab else "")


def check(cx, cy, p):
    """Green circle with a tick that draws in as p goes 0→1."""
    g = f'<circle cx="{cx}" cy="{cy}" r="56" fill="{GRN}" stroke="{BLK}" stroke-width="8"/>'
    if p > 0:
        g += f'<path d="M{cx-28} {cy+2} L{cx-8} {cy+24} L{cx+30} {cy-22}" fill="none" stroke="{WHT}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="110" stroke-dashoffset="{110*(1-p):.1f}"/>'
    return g


def d0(t, T):
    out = head(t, "死亡保険金の非課税枠", 84, "500万円×相続人の数", 88)
    out += umbrella(360, 720, pop(t, 0.15))
    for k, dx in enumerate((-110, 0, 110)):
        out += grp(360 + dx, 935, pop(t, 0.4 + k * 0.12), coin(360 + dx, 935 - 10 * abs(math.sin(t * 5 + k)), 44))
    t0 = 0.45 * T
    x = 900 - 90 * prog(t, t0, 0.35) + 110 * prog(t, t0 + 0.35, 0.5)
    out += monster(x, 800, PUR, t, 0.7 * pop(t, 0.3), chomp=t < t0 + 0.35, rot=14 * prog(t, t0 + 0.35, 0.5))
    return out + grp(820, 600, pop(t, 0.5), pill(820, 600, "相続税", 46, 240, PUR))


def d1(t, T):
    out = head(t, "相続人が3人なら", 84, "1,500万円まで", 116)
    n = 0
    for k, (lab, col) in enumerate((("妻", PNK), ("子", BLU), ("子", GRN))):
        cx, t0 = 230 + k * 310, 0.15 + k * 0.22 * T
        out += grp(cx, 650, pop(t, t0), person(cx, 650 - 8 * abs(math.sin(t * 5 + k)), col, lab))
        out += grp(cx, 815, pop(t, t0 + 0.25), pill(cx, 815, "500万円", 46, 250))
        n += t >= t0 + 0.25
    if n:
        out += grp(540, 930, pop(t, 0.15 + (n - 1) * 0.22 * T + 0.25, 0.25), txt(540, 978, f"合計 {n*500:,}万円", 104, PNK))
    return out


def d2(t, T):
    out = head(t, "条件は2つ", 84, "払った人と受け取る人", 88)
    rows = (("保険料を払っていたのは", "亡くなった人", 0.15, 0.3 * T), ("保険金を受け取るのは", "相続人", 0.5 * T, 0.5 * T + 0.5))
    for k, (a, b, t0, tc) in enumerate(rows):
        y = 550 + k * 228
        inner = card(100, y, 880, 204) + txt(260, y + 74, a, 44, BLK, "start") + txt(260, y + 162, b, 80, PNK, "start")
        out += grp(540, y + 102, pop(t, t0), inner)
        out += grp(175, y + 102, pop(t, tc, 0.3), check(175, y + 102, prog(t, tc + 0.15, 0.35)))
    return out


def d3(t, T):
    out = head(t, "保険料を払った人で", 84, "税金の種類が変わる", 96)
    rows = (("亡くなった本人", "相続税", PUR), ("受け取る人", "所得税", RED), ("ほかの人", "贈与税", BLU))
    for k, (who, tax, col) in enumerate(rows):
        y, t0 = 550 + k * 150, 0.15 + k * 0.26 * T
        out += grp(300, y + 62, pop(t, t0), card(100, y, 400, 124, txt(300, y + 80, who, 50)))
        f = ((t - t0) * 0.9) % 1.0
        if t > t0 + 0.3:
            out += coin(520 + 130 * f, y + 62, 26)
        out += grp(820, y + 62, pop(t, t0 + 0.45), pill(820, y + 62, tax, 58, 300, col))
    return out


def d4(t, T):
    out = head(t, "枠をこえた分だけ", 84, "相続税の対象になる", 96)
    x0, y, w, h = 140, 690, 800, 120
    t1, t2 = 0.3 * T, 0.6 * T
    out += grp(540, 610, pop(t, 0.15), txt(540, 630, "保険金 2,000万円", 60))
    out += grp(540, y + 60, pop(t, 0.2), f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="12" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>')
    out += grp(x0 + 300, y + 60, pop(t, t1), txt(x0 + 300, y + 80, "非課税 1,500万円", 56))
    c = prog(t, t2, 0.5)
    if c > 0:
        out += f'<rect x="{x0+600}" y="{y+4}" width="{196*c:.1f}" height="{h-8}" rx="8" fill="{PNK}"/>'
        out += f'<line x1="{x0+600}" y1="{y+4}" x2="{x0+600}" y2="{y+h-4}" stroke="{BLK}" stroke-width="6"/>'
    out += grp(700, 910, pop(t, t2 + 0.4) * (1 + 0.03 * math.sin(t * 9)), txt(700, 950, "500万円が対象", 92, PNK))
    return out


def d5(t, T):
    out = head(t, "だれが払い", 84, "だれが受け取るか確認", 88)
    doc = card(420, 550, 240, 280) + f'<rect x="420" y="550" width="240" height="64" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(540, 598, "保険の書類", 40, WHT)
    for k in range(3):
        doc += f'<line x1="452" y1="{664+k*52}" x2="{628 - 50 * (k == 2)}" y2="{664+k*52}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(540, 690 - 12 * abs(math.sin(t * 5)), pop(t, 0.2), doc, rot=3 * math.sin(t * 3))
    out += grp(230, 700, 0.9 * pop(t, 0.3), person(230, 700, BLU))
    out += grp(850, 700, 0.9 * pop(t, 0.4), person(850, 700, GRN))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["死亡保険金には、非課税の枠があります。", "500万円かける、ソウゾクニンの数。"], cap="保険金を守る非課税の枠", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.4, "pop"), ("f0.45", "chomp"), ("f0.45+0.4", "ding")]),
    dict(narr=["ソウゾクニンが3人なら、1,500万円まで、相続税がかかりません。"], cap="500万円×3人", note="※人数は法律で決まった相続人の数", draw=d1,
         sfx=[(0.0, "whoosh"), (0.4, "tick"), ("f0.22+0.4", "tick"), ("f0.44+0.4", "ding")]),
    dict(narr=["条件は、亡くなった人が保険料を払い、ソウゾクニンが受け取ること。"], cap="相続人以外は枠なし", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "tick"), ("f0.5", "pop"), ("f0.5+0.5", "tick")]),
    dict(narr=["保険料を払った人によって、税金が変わります。", "相続税、所得税、贈与税の3通り。"], cap="相続税・所得税・贈与税", draw=d3,
         sfx=[(0.0, "whoosh"), (0.6, "pop"), ("f0.26+0.6", "pop"), ("f0.52+0.6", "pop")]),
    dict(narr=["枠をこえた分は、相続税の計算の対象になります。"], cap="こえた分は対象になる", note="※相続人3人・保険金 合計2,000万円の例", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.3", "pop"), ("f0.6", "swish"), ("f0.6+0.4", "ding")]),
    dict(narr=["だれが払い、だれが受け取るか、確認しよう。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v070_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v070_shibohoken.mp4")
