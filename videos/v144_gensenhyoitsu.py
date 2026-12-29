"""#144 源泉徴収票はいつもらえる？もらえないときは
国税庁「F5-4 源泉徴収票不交付の届出手続」・「源泉徴収票不交付の届出書を提出される前に、ご確認ください」:
・源泉徴収票が交付される期限：中途退職の場合は退職後1か月、それ以外は翌年1月31日（所得税法第226条）。
・もらえないときは、まず自分で勤務先に交付を求める。いつ・どこで・誰に・どのような方法で求めたか記録を残す。
・それでも交付されないとき、税務署に「源泉徴収票不交付の届出書」を提出できる（交付期限を過ぎたあと）。
・届出後、税務署が勤務先に対して源泉徴収票を交付するよう行政指導を行う（法律上の拘束力はない）。
・すでに交付された源泉徴収票の再発行はこの届出の対象外。勤務先に直接依頼する。
Sources (fetched 2026-12-29 JST):
国税庁 F5-4 源泉徴収票不交付の届出手続 https://www.nta.go.jp/taxes/tetsuzuki/shinsei/annai/hotei/23100017.htm
国税庁 「源泉徴収票不交付の届出書」を提出される前に https://www.nta.go.jp/taxes/tetsuzuki/shinsei/annai/hotei/pdf/0023005-034.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN = "#FFD9B0"
GRY = "#D8D8D8"


def person(cx, cy, col, happy=True):
    m = (f'<path d="M{cx-14:.1f} {cy-40:.1f} Q{cx:.1f} {cy-26:.1f} {cx+14:.1f} {cy-40:.1f}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>' if happy else
         f'<path d="M{cx-14:.1f} {cy-32:.1f} Q{cx:.1f} {cy-44:.1f} {cx+14:.1f} {cy-32:.1f}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    return (f'<path d="M{cx-64:.1f} {cy+110:.1f} L{cx-64:.1f} {cy+36:.1f} Q{cx-64:.1f} {cy-10:.1f} {cx:.1f} {cy-10:.1f} Q{cx+64:.1f} {cy-10:.1f} {cx+64:.1f} {cy+36:.1f} L{cx+64:.1f} {cy+110:.1f} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="{cx:.1f}" cy="{cy-56:.1f}" r="44" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
            f'<circle cx="{cx-15:.1f}" cy="{cy-60:.1f}" r="6" fill="{BLK}"/><circle cx="{cx+15:.1f}" cy="{cy-60:.1f}" r="6" fill="{BLK}"/>' + m)


def paper(cx, cy, w=150, h=190, title="", tsize=34, mark=""):
    """A sheet of paper with a pink title strip and grey lines."""
    x, y = cx - w / 2, cy - h / 2
    g = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    g += f'<rect x="{x+12:.1f}" y="{y+12:.1f}" width="{w-24}" height="{h*0.2:.1f}" rx="6" fill="{PNK}"/>'
    if title:
        g += txt(cx, y + 12 + h * 0.1 + tsize * 0.36, title, tsize, WHT)
    n = 4
    for k in range(n):
        ly = y + h * 0.36 + k * h * 0.15
        g += f'<line x1="{x+22:.1f}" y1="{ly:.1f}" x2="{x+w-(22 if k < n-1 else w*0.45):.1f}" y2="{ly:.1f}" stroke="{GRY}" stroke-width="{max(6, h*0.04):.1f}" stroke-linecap="round"/>'
    if mark:
        g += txt(cx, cy + h * 0.28, mark, h * 0.5, PNK)
    return g


def building(cx, cy, col=BLU, w=180, h=200):
    x, y = cx - w / 2, cy - h / 2
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(2):
        for c in range(3):
            g += f'<rect x="{x+22+c*(w-44-36)/2:.1f}" y="{y+24+r*52}" width="36" height="34" rx="4" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{cx-22}" y="{y+h-66}" width="44" height="66" fill="{BLK}"/>'
    return g


def arrow(x1, y, x2, p, col=BLK):
    if p <= 0:
        return ""
    xe = x1 + (x2 - x1) * p
    return (f'<line x1="{x1}" y1="{y}" x2="{xe:.1f}" y2="{y}" stroke="{col}" stroke-width="14" stroke-linecap="round"/>'
            f'<polygon points="{xe:.1f},{y-26} {xe+36:.1f},{y} {xe:.1f},{y+26}" fill="{col}"/>')


def d0(t, T):
    out = head(t, "源泉徴収票は", 80, "1月31日までに届く", 100)
    cal = (card(130, 560, 360, 400) + f'<path d="M130 650 L130 580 Q130 560 150 560 L470 560 Q490 560 490 580 L490 650 Z" fill="{RED}" stroke="{BLK}" stroke-width="8"/>'
           + txt(310, 628, "1月", 60, WHT) + txt(310, 870, "31", 190, BLK))
    out += grp(310, 760, pop(t, 0.1), cal)
    p = prog(t, 0.4 * T, 0.6)
    if p > 0:
        out += f'<circle cx="310" cy="805" r="128" fill="none" stroke="{PNK}" stroke-width="16" stroke-linecap="round" stroke-dasharray="{805*p:.1f} 900" transform="rotate(-90 310 805)"/>'
    q = prog(t, 0.5 * T, 0.6)
    px = 1250 - 500 * q
    out += grp(px, 770, 1, paper(px, 770 + 8 * math.sin(t * 5), 290, 370, "源泉徴収票", 44), rot=6 * (1 - q) + 2 * math.sin(t * 3))
    return out


def d1(t, T):
    out = head(t, "年の途中でやめた人は", 80, "退職から1か月以内", 100)
    out += f'<line x1="170" y1="760" x2="930" y2="760" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    t1, d = 0.3 * T, 0.35 * T
    p = prog(t, t1, d)
    if p > 0:
        out += f'<rect x="220" y="736" width="{600*p:.1f}" height="48" rx="10" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
    for k in range(5):
        out += f'<line x1="{220+150*k}" y1="740" x2="{220+150*k}" y2="780" stroke="{BLK}" stroke-width="6"/>'
    out += grp(220, 620, pop(t, 0.15), f'<line x1="220" y1="640" x2="220" y2="736" stroke="{BLK}" stroke-width="8"/>' + pill(220, 615, "退職", 46, 200))
    out += grp(820, 620, pop(t, t1 + d), f'<line x1="820" y1="640" x2="820" y2="736" stroke="{BLK}" stroke-width="8"/>' + pill(820, 615, "1か月", 46, 220, GRN))
    out += grp(220, 900, pop(t, 0.2), grp(220, 900, 0.72, person(220, 890, BLU)))
    q = prog(t, t1 + d + 0.25, 0.6)
    px = 820 - 470 * q
    out += grp(px, 890, pop(t, t1 + d + 0.05), paper(px, 890 - 60 * math.sin(math.pi * q), 110, 140), rot=-8 * math.sin(math.pi * q))
    return out


def d2(t, T):
    out = head(t, "もらえないときは", 80, "まず会社にたのむ", 104)
    out += grp(790, 740, pop(t, 0.15), building(790, 740, BLU, 220, 240))
    out += grp(790, 580, pop(t, 0.25), pill(790, 575, "会社", 44, 200))
    p = prog(t, 0.12 * T, 1.1)
    px = 170 + 300 * p
    py = 800 - (12 * abs(math.sin(t * 9)) if p < 1 else 0)
    out += grp(px, 800, pop(t, 0.1), person(px, py, PNK))
    bub = (f'<rect x="{px-150:.1f}" y="570" width="300" height="100" rx="30" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
           f'<polygon points="{px-20:.1f},666 {px+24:.1f},666 {px+4:.1f},700" fill="{WHT}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
           f'<rect x="{px-24:.1f}" y="656" width="52" height="12" fill="{WHT}"/>' + txt(px, 638, "ください", 50, PNK))
    out += grp(px, 620, pop(t, 0.12 * T + 1.0), bub)
    out += grp(540, 962, pop(t, 0.55 * T) * (1 + 0.03 * math.sin(t * 8)), pill(540, 962, "いつ・だれに を記録", 44, 560, PNK))
    return out


def d3(t, T):
    out = head(t, "それでもダメなら", 80, "税務署に届け出る", 104)
    out += grp(170, 760, pop(t, 0.1), grp(170, 760, 0.75, person(170, 740, PNK)))
    out += grp(540, 740, pop(t, 0.18), building(540, 740, GRN))
    out += grp(880, 740, pop(t, 0.26), building(880, 740, BLU))
    for k, (cx, lab) in enumerate(((170, "あなた"), (540, "税務署"), (880, "会社"))):
        out += grp(cx, 900, pop(t, 0.15 + k * 0.08), pill(cx, 900, lab, 40, 210))
    t1, t2 = 0.15 * T, 0.58 * T
    p1, p2 = prog(t, t1, 0.7), prog(t, t2, 0.7)
    out += arrow(255, 740, 390, p1)
    out += arrow(650, 740, 735, p2, PNK)
    out += grp(330, 585, pop(t, t1 + 0.3), pill(330, 585, "不交付の届出書", 40, 380, PNK))
    out += grp(760, 585, pop(t, t2 + 0.3) * (1 + 0.04 * math.sin(t * 9)), pill(760, 585, "指導", 46, 190))
    if 0 < p1 < 1:
        out += paper(255 + 150 * p1, 690, 60, 76)
    return out


def d4(t, T):
    out = head(t, "ただしなくしたときは", 80, "会社に再発行をたのむ", 88)
    wob = 8 * math.sin(t * 4)
    out += grp(260, 740, pop(t, 0.1), paper(260, 740, 230, 300, "", 34, "？"), rot=wob)
    out += grp(790, 740, pop(t, 0.2), building(790, 740, BLU, 220, 240))
    out += grp(790, 575, pop(t, 0.3), pill(790, 575, "会社", 44, 200))
    t1 = 0.5 * T
    out += arrow(410, 740, 610, prog(t, t1, 0.6), PNK)
    out += grp(510, 660, pop(t, t1 + 0.4) * (1 + 0.04 * math.sin(t * 9)), pill(510, 655, "再発行", 44, 230, PNK))
    x = pill(430, 958, "届け出は対象外", 44, 420, BLK)
    out += grp(430, 958, pop(t, 0.15 * T), x)
    return out


def d5(t, T):
    out = head(t, "1月31日をすぎたら", 80, "会社に聞いてみよう", 96)
    for k, cx in enumerate((250, 540, 830)):
        cy = 690 - 22 * abs(math.sin(t * 6 + k * 0.8))
        out += grp(cx, 690, pop(t, 0.2 + k * 0.15), paper(cx, cy, 160, 200), rot=(k - 1) * 8)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["源泉徴収票は、次の年の1月31日までに、会社から渡される決まりです。"], cap="1月31日までに交付", note="※年末まで勤めた人の場合", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.4", "swish"), ("f0.5+0.6", "ding")]),
    dict(narr=["年の途中でやめた人は、退職から1か月以内。"], cap="退職後は1か月以内", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "swish"), ("f0.65", "ding")]),
    dict(narr=["もらえないときは、まず会社に頼む。", "いつ、だれに頼んだか、記録しよう。"], cap="まず会社に求める", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.12+0.3", "tick"), ("f0.12+0.7", "tick"), ("f0.12+1.0", "pop"), ("f0.55", "ding")]),
    dict(narr=["ダメなら、税務署に、不交付の届出書を出せます。", "税務署が会社に、渡すように、指導します。"], cap="税務署が会社に指導", note="※指導に法律上の拘束力はない", draw=d3,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.15", "swish"), ("f0.58", "swish"), ("f0.58+0.3", "ding")]),
    dict(narr=["ただし、なくしたときの再発行は対象外。", "会社に直接、頼みます。"], cap="再発行は会社へ", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.15+0.4", "tick"), ("f0.5", "swish"), ("f0.5+0.4", "ding")]),
    dict(narr=["1月31日をすぎたら、会社に確認。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v144_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v144_gensenhyoitsu.mp4")
