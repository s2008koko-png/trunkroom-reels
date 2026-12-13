"""#098 配偶者の税額の軽減（相続税） — 被相続人の配偶者が遺産分割や遺贈により実際に取得した正味の遺産額が、
(1) 1億6千万円 (2) 配偶者の法定相続分相当額 のどちらか多い金額までは、配偶者に相続税はかからない。
配偶者が実際に取得した財産を基に計算。税額軽減の明細を記載した相続税の申告書（または更正の請求書）の提出が必要。
申告期限までに分割されていない財産は原則対象外。ただし「申告期限後3年以内の分割見込書」を添付して申告し、
申告期限から3年以内に分割したときは対象。隠蔽・仮装された財産は対象外。［令和8年4月1日現在法令等］
Sources (fetched 2026-12-13):
国税庁 No.4158 配偶者の税額の軽減
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/sozoku/4158.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN, PUR = "#FFD9B0", "#8E6BFF"


def person(cx, cy, col=PUR, s=1.0, smile=True):
    """Simple person ~200 wide, ~300 tall; cy = centre of the head."""
    g = (f'<path d="M{cx-100} {cy+230} L{cx-100} {cy+150} Q{cx-100} {cy+70} {cx} {cy+66} Q{cx+100} {cy+70} {cx+100} {cy+150} L{cx+100} {cy+230} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="74" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-74} {cy-8} Q{cx-70} {cy-86} {cx} {cy-82} Q{cx+70} {cy-86} {cx+74} {cy-8} Q{cx+30} {cy-46} {cx-74} {cy-8} Z" fill="{BLK}"/>'
         f'<circle cx="{cx-26}" cy="{cy+8}" r="8" fill="{BLK}"/><circle cx="{cx+26}" cy="{cy+8}" r="8" fill="{BLK}"/>')
    g += (f'<path d="M{cx-24} {cy+34} Q{cx} {cy+56} {cx+24} {cy+34}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>' if smile else
          f'<line x1="{cx-18}" y1="{cy+40}" x2="{cx+18}" y2="{cy+40}" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>')
    return grp(cx, cy + 80, s, g)


def stamp(cx, cy, text, size=76, w=440):
    h = size * 1.7
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="16" fill="{WHT}" stroke="{PNK}" stroke-width="12"/>'
            + txt(cx, cy + size * 0.36, text, size, PNK))


def paper(x, y, title, w=280, h=330):
    g = card(x, y, w, h) + txt(x + w / 2, y + 72, title, 34, BLK)
    for k in range(4):
        g += f'<line x1="{x+36}" y1="{y+124+k*48}" x2="{x+w-36-(60 if k == 3 else 0)}" y2="{y+124+k*48}" stroke="{BLK}" stroke-width="8" opacity="0.35" stroke-linecap="round"/>'
    return g


def office(x, y, lab, col=BLU):
    g = f'<rect x="{x}" y="{y+56}" width="240" height="170" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<rect x="{x-14}" y="{y}" width="268" height="60" rx="10" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(3):
        g += f'<rect x="{x+28+k*68}" y="{y+86}" width="44" height="50" fill="{col}" opacity="0.55"/>'
    g += f'<rect x="{x+96}" y="{y+160}" width="48" height="66" fill="{BLK}"/>'
    return g + txt(x + 120, y + 44, lab, 40, WHT)


def d0(t, T):
    out = head(t, "夫や妻が相続するとき", 84, "1億6千万円まで0円", 100)
    out += person(220, 640 - 8 * abs(math.sin(t * 5)), PUR, pop(t, 0.15))
    out += grp(220, 955, pop(t, 0.3), pill(220, 955, "夫・妻", 46, 230))
    tn = 0.3 * T
    out += grp(650, 660, pop(t, tn), txt(650, 705, "1億6千万円", 116, BLK))
    out += grp(650, 760, pop(t, tn + 0.2, 0.3), txt(650, 785, "まで", 60, BLK))
    ts = 0.55 * T
    out += grp(650, 890, pop(t, ts) * (1 + 0.03 * math.sin(t * 8)), stamp(650, 890, "相続税 0円", 80, 500), rot=-6)
    return out


def d1(t, T):
    out = head(t, "もっと多くても", 92, "法定相続分まで0円", 100)
    base = 930
    out += f'<line x1="150" y1="{base+4}" x2="930" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    cols = [(330, 170, GLD, "1億6千万円", 0.1 * T), (750, 300, PNK, "法定相続分", 0.38 * T)]
    for cx, hh, col, lab, t0 in cols:
        h = hh * prog(t, t0, 0.7)
        if h > 1:
            out += f'<rect x="{cx-110}" y="{base-h:.1f}" width="220" height="{h:.1f}" rx="10" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
        out += grp(cx, base + 50, pop(t, t0, 0.3), txt(cx, base + 62, lab, 48, BLK))
    out += grp(330, 700, pop(t, 0.38 * T + 0.2, 0.3), pill(330, 690, "法律で決まった取り分 →", 34, 400, WHT, BLK))
    tw = 0.7 * T
    out += grp(750, 585, pop(t, tw) * (1 + 0.03 * math.sin(t * 8)), pill(750, 585, "多いほう", 54, 320))
    return out


def d2(t, T):
    out = head(t, "計算のもとは", 92, "実際に受け取った財産", 88)
    out += person(800, 640 - 8 * abs(math.sin(t * 5)), PUR, pop(t, 0.15))
    out += grp(800, 955, pop(t, 0.3), pill(800, 955, "配偶者", 46, 230))
    tm = 0.35 * T
    p = prog(t, tm, 1.0)
    hx = 110 + 330 * p
    out += grp(hx + 65, 700, pop(t, 0.25), icon("house", hx, 620))
    for k in range(3):
        pk = prog(t, tm + 0.25 + k * 0.2, 0.9)
        x = 150 + k * 90 + (290 - k * 20) * pk
        y = 880 - 70 * math.sin(math.pi * pk)
        out += grp(x, y, pop(t, 0.3 + k * 0.08, 0.25), coin(x, y, 38))
    out += grp(330, 585, pop(t, 0.2, 0.3), pill(330, 575, "遺産", 44, 180))
    return out


def d3(t, T):
    out = head(t, "ただし使うには", 92, "申告書の提出が必要", 96)
    out += grp(800, 720, pop(t, 0.2), office(680, 620, "税務署"))
    tm = 0.35 * T
    p = prog(t, tm, 1.0)
    x = 120 + 230 * p
    out += grp(x + 140, 745, pop(t, 0.15) * (1 - 0.25 * p), paper(x, 580, "相続税の申告書"), rot=-6 + 6 * p)
    out += grp(800, 930, pop(t, tm + 1.0) * (1 + 0.03 * math.sin(t * 8)), pill(800, 930, "提出", 56, 220, PNK))
    return out


def d4(t, T):
    out = head(t, "分け方が未定の財産は", 84, "原則 対象外", 124)
    cx, cy, r = 320, 760, 190
    ts = 0.5 * T
    q = prog(t, ts, 0.5)
    pie = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GLD}" stroke="{BLK}" stroke-width="10"/>'
    if q > 0:
        pie += f'<path d="M{cx} {cy} L{cx} {cy-r} A{r} {r} 0 0 1 {cx+r*math.sin(2.2):.1f} {cy-r*math.cos(2.2):.1f} Z" fill="{PNK}" stroke="{BLK}" stroke-width="10" stroke-linejoin="round" opacity="{q:.2f}"/>'
        for a in (0, 2.2, 4.3):
            pie += f'<line x1="{cx}" y1="{cy}" x2="{cx+r*q*math.sin(a):.1f}" y2="{cy-r*q*math.cos(a):.1f}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    else:
        pie += txt(cx, cy + 70 + 10 * math.sin(t * 6), "？", 200, BLK)
    out += grp(cx, cy, pop(t, 0.15), pie)
    out += grp(740, 640, pop(t, 0.3) * (1 - prog(t, ts, 0.3)), stamp(740, 640, "対象外", 80, 360), rot=5)
    out += grp(740, 640, pop(t, ts + 0.2), pill(740, 620, "3年以内に", 60, 400) + pill(740, 750, "分ければ", 60, 400))
    out += grp(740, 890, pop(t, ts + 0.5) * (1 + 0.03 * math.sin(t * 8)), stamp(740, 890, "対象になる", 70, 440), rot=-4)
    return out


def d5(t, T):
    out = head(t, "配偶者の相続には", 92, "大きな軽減がある", 110)
    out += person(300, 600 - 14 * abs(math.sin(t * 6)), PUR, 0.8 * pop(t, 0.2))
    out += grp(605, 690, pop(t, 0.3), icon("house", 540, 620))
    out += grp(820, 700, pop(t, 0.4), coin(820, 700 - 14 * abs(math.sin(t * 6 + 1)), 52))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["夫や妻が遺産を相続するとき、1億6千万円までは、相続税がかかりません。"], cap="配偶者の税額の軽減", note="※配偶者が実際に受け取った遺産額", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "pop"), ("f0.55", "ding")]),
    dict(narr=["1億6千万円か、法定相続分。", "多いほうまで、かかりません。"], cap="どちらか多いほうまで", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.38", "tick"), ("f0.7", "ding")]),
    dict(narr=["計算のもとになるのは、配偶者が実際に受け取った財産です。"], cap="実際に受け取った分で計算", csize=58, draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.35", "swish"), ("f0.35+1.0", "tick")]),
    dict(narr=["ただし、使うには、相続税の申告書を出す必要があります。"], cap="申告書を出して使える", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.35", "swish"), ("f0.35+1.0", "ding")]),
    dict(narr=["分け方が未定の財産は、原則、対象外。", "3年以内に分ければ、対象になります。"], cap="未分割は原則 対象外", note="※申告期限から3年以内・分割見込書が必要", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "drop"), ("f0.5", "swish"), ("f0.5+0.5", "ding")]),
    dict(narr=["配偶者の相続には、大きな軽減があります。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v098_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v098_haigushakeigen.mp4")
