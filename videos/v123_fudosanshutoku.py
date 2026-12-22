"""#123 不動産取得税 — 家や土地を手に入れたとき一度だけかかる都道府県の税金
課税するのは不動産がある都道府県。納めるのは不動産を取得した人（有償・無償を問わない。相続による取得は除く）。
課税標準は原則 固定資産課税台帳の評価額（買った値段ではない）。
税率：標準税率（本則）4%。住宅と土地は特例で3%（令和9年3月31日まで）。
新築住宅の特例：評価額から1,200万円を控除（床面積などの要件あり）。
計算例：新築住宅（建物）の評価額1,500万円 →（1,500万円−1,200万円）×3%＝9万円。
Sources (fetched 2026-12-22):
総務省 地方税制度 不動産取得税 https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/150790_17.html
総務省 地方税制度 不動産取得税（税率・特例の概要） https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/149767_11.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def house(cx, cy, s=1.0, roof=BLU):
    """Big house ~300px wide centred at (cx, cy)."""
    g = (f'<rect x="{cx-120}" y="{cy-20}" width="240" height="170" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<polygon points="{cx-160},{cy-14} {cx},{cy-150} {cx+160},{cy-14}" fill="{roof}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-30}" y="{cy+50}" width="60" height="100" fill="{BLK}"/>'
         f'<rect x="{cx+50}" y="{cy+20}" width="50" height="50" fill="{YEL}" stroke="{BLK}" stroke-width="6"/>'
         f'<rect x="{cx-100}" y="{cy+20}" width="50" height="50" fill="{YEL}" stroke="{BLK}" stroke-width="6"/>')
    return grp(cx, cy, s, g)


def letter(cx, cy, s=1.0, rot=0.0, label="税"):
    g = (f'<rect x="{cx-110}" y="{cy-70}" width="220" height="140" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-110} {cy-64} L{cx} {cy+10} L{cx+110} {cy-64}" fill="none" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy+22}" r="34" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>' + txt(cx, cy + 38, label, 44, WHT))
    return grp(cx, cy, s, g, rot=rot)


def office(cx, cy, s=1.0):
    g = (f'<rect x="{cx-130}" y="{cy-60}" width="260" height="200" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<polygon points="{cx-150},{cy-60} {cx},{cy-140} {cx+150},{cy-60}" fill="{GRN}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    for k in range(4):
        g += f'<rect x="{cx-106+k*62}" y="{cy-36}" width="26" height="176" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def maru(cx, cy, r=46):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="18"/>'


def batsu(cx, cy, r=42):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{RED}" stroke-width="20" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{RED}" stroke-width="20" stroke-linecap="round"/>')


def d0(t, T):
    out = head(t, "家を買うと 一度だけ", 76, "評価額の3%の税金", 96)
    out += house(330, 800, pop(t, 0.15))
    tp = 0.4 * T
    p = prog(t, tp, 0.6)
    x = 1150 - 400 * p
    out += letter(x, 700 + 10 * math.sin(t * 5), 1.0 if t > tp else 0, rot=-8 + 6 * math.sin(t * 4))
    wob = 1 + 0.06 * math.sin(t * 9)
    out += grp(760, 900, pop(t, tp + 0.6) * wob, pill(760, 900, "3%", 80, 260, PNK))
    return out


def d1(t, T):
    out = head(t, "かけるのは", 76, "都道府県", 130)
    out += house(250, 800, 0.75 * pop(t, 0.2))
    out += office(800, 790, 0.9 * pop(t, 0.35))
    out += grp(800, 590, pop(t, 0.5), pill(800, 590, "都道府県", 44, 260))
    # the tax letter travels from the office to the house, again and again
    c = ((t - 0.8) % 1.8) / 1.2
    if t > 0.8 and c < 1:
        e = 1 - (1 - c) ** 2
        out += letter(680 - 320 * e, 820 - 120 * math.sin(math.pi * e), 0.5, rot=-10)
    return out


def d2(t, T):
    out = head(t, "もとになるのは", 76, "買った値段じゃない", 96)
    out += grp(300, 760, pop(t, 0.2), card(110, 580, 380, 360, txt(300, 660, "買った値段", 52) + coin(230, 790, 52) + coin(300, 770, 52) + coin(370, 790, 52)))
    tb = 0.3 * T
    out += grp(300, 780, pop(t, tb), batsu(300, 780, 110))
    tm = 0.55 * T
    inner = txt(780, 660, "評価額", 60) + house(780, 790, 0.5)
    out += grp(780, 760, pop(t, tm) * (1 + 0.03 * math.sin(t * 8)), card(590, 580, 380, 360, inner))
    out += grp(900, 880, pop(t, tm + 0.35), maru(900, 880, 40))
    return out


def d3(t, T):
    out = head(t, "新築の住宅は", 76, "1,200万円を引ける", 96)
    x0, y, full = 120, 600, 840
    cut = full * 1200 / 1500
    tc = 0.3 * T
    p = prog(t, tc, 0.8)
    out += grp(540, 570, pop(t, 0.2), txt(540, 580, "評価額 1,500万円", 50))
    # the 1,200万円 part drops away
    out += grp(x0 + cut / 2, y + 60, 1.0 if t > 0.25 else 0,
               f'<rect x="{x0}" y="{y + 300 * p * p:.1f}" width="{cut}" height="120" rx="12" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
               + txt(x0 + cut / 2, y + 80 + 300 * p * p, "−1,200万円", 62, WHT), rot=-10 * p, op=1 - p)
    out += grp(x0 + cut + (full - cut) / 2, y + 60, pop(t, 0.25),
               f'<rect x="{x0+cut}" y="{y}" width="{full-cut}" height="120" rx="12" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(x0 + cut + (full - cut) / 2, y + 76, "300万", 46, WHT))
    te = 0.62 * T
    out += grp(540, 810, pop(t, te), txt(540, 830, "300万円 × 3%", 76))
    out += grp(540, 940, pop(t, te + 0.5) * (1 + 0.04 * math.sin(t * 9)), pill(540, 940, "税金 9万円", 64, 460, PNK))
    return out


def d4(t, T):
    out = head(t, "もらった家にも", 76, "かかる", 130)
    items = [("買う", 0.12 * T, True), ("もらう", 0.32 * T, True), ("相続", 0.62 * T, False)]
    for k, (lab, t0, ok) in enumerate(items):
        x = 100 + k * 300
        inner = house(x + 140, 690, 0.42, roof=(BLU, GRN, GLD)[k]) + txt(x + 140, 830, lab, 64)
        out += grp(x + 140, 740, pop(t, t0), card(x, 560, 280, 300, inner))
        mark = maru(x + 140, 930, 42) if ok else batsu(x + 140, 930, 40)
        out += grp(x + 140, 930, pop(t, t0 + 0.4), mark)
    return out


def d5(t, T):
    out = head(t, "家を買う前に", 76, "税金も予算に", 120)
    out += house(300, 690 - 10 * abs(math.sin(t * 5)), 0.62 * pop(t, 0.2))
    out += grp(560, 700, pop(t, 0.4), txt(560, 735, "＋", 110))
    out += letter(790, 690, 0.8 * pop(t, 0.55), rot=6 * math.sin(t * 4))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["家を買うと、一度だけ来る税金があります。", "不動産取得税。税率は3パーセントです。"], cap="不動産取得税", note="※土地・住宅は令和9年3月31日まで3%", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "swish"), ("f0.4+0.6", "ding")]),
    dict(narr=["かけるのは、不動産がある都道府県です。"], cap="不動産がある都道府県", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.8, "swish")]),
    dict(narr=["計算のもとは、買った値段ではありません。", "固定資産税と同じ、評価額です。"], cap="評価額をもとに計算", note="※原則 固定資産課税台帳の評価額", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "drop"), ("f0.55", "pop"), ("f0.55+0.35", "ding")]),
    dict(narr=["新築の住宅は、評価額から1200万円を引けます。", "評価額1500万円なら、税金は9万円。"], cap="（1,500−1,200）×3%", note="※新築住宅の建物の計算例・床面積などの条件あり", draw=d3,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), ("f0.3", "drop"), ("f0.62", "tick"), ("f0.62+0.5", "ding")]),
    dict(narr=["もらった家にも、かかります。", "ただし、相続ではかかりません。"], cap="相続はかからない", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.32", "pop"), ("f0.62", "pop"), ("f0.62+0.4", "tick")]),
    dict(narr=["家の予算には、この税金も入れておこう。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.55, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v123_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v123_fudosanshutoku.mp4")
