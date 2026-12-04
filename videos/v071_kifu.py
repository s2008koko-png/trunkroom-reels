"""#071 寄附金控除 — 対象の団体に寄付すると（寄付の合計−2,000円）を所得から引ける。認定NPO法人などは税額控除も選べる。
Sources (fetched 2026-12-04, 令和8年4月1日現在法令等):
国税庁 No.1150 一定の寄附金を支払ったとき（寄附金控除） https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1150.htm
国税庁 No.1263 認定NPO法人に寄附をしたとき https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1263.htm
国税庁 暮らしの税情報（令和8年度版）寄附金を支出したとき https://www.nta.go.jp/publication/pamph/koho/kurashi/html/04_3.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def heart(cx, cy, r, col=PNK):
    return (f'<path d="M{cx} {cy+r} C{cx-r*1.9} {cy-r*0.2} {cx-r*0.9} {cy-r*1.4} {cx} {cy-r*0.45} '
            f'C{cx+r*0.9} {cy-r*1.4} {cx+r*1.9} {cy-r*0.2} {cx} {cy+r} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')


def box(cx, cy):
    """Donation box ~300 wide: slot on top, heart on the front."""
    return (f'<rect x="{cx-150}" y="{cy-90}" width="300" height="230" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{cx-170}" y="{cy-120}" width="340" height="56" rx="14" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{cx-70}" y="{cy-100}" width="140" height="16" rx="8" fill="{BLK}"/>' + heart(cx, cy + 30, 52))


def hall(x, y):
    """Public office: roof, four columns, steps (130x140 like kit icons)."""
    g = (f'<polygon points="{x-6},{y+50} {x+65},{y+2} {x+136},{y+50}" fill="{BLU}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="{x-6}" y="{y+118}" width="142" height="22" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>')
    for k in range(4):
        g += f'<rect x="{x+8+k*33}" y="{y+56}" width="16" height="60" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
    return g


def star(cx, cy, r, col=GLD):
    pts = " ".join(f"{cx + (r if k % 2 == 0 else r * 0.45) * math.sin(k * math.pi / 5):.1f},{cy - (r if k % 2 == 0 else r * 0.45) * math.cos(k * math.pi / 5):.1f}" for k in range(10))
    return f'<polygon points="{pts}" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'


def receipt(cx, cy, w=170, h=230):
    """Receipt with a zig-zag bottom edge."""
    x, y = cx - w / 2, cy - h / 2
    zig = " ".join(f"L{x + w - (k + 1) * w / 6:.1f} {y + h - (18 if k % 2 == 0 else 0)}" for k in range(6))
    g = f'<path d="M{x} {y} L{x+w} {y} L{x+w} {y+h} {zig} Z" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    g += txt(cx, y + 56, "領収書", 40)
    for k in range(3):
        g += f'<line x1="{x+26}" y1="{y+92+k*36}" x2="{x+w-26-40*(k==2)}" y2="{y+92+k*36}" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>'
    return g


def cross(cx, cy, s):
    g = (f'<line x1="{cx-60}" y1="{cy-60}" x2="{cx+60}" y2="{cy+60}" stroke="{PNK}" stroke-width="24" stroke-linecap="round"/>'
         f'<line x1="{cx+60}" y1="{cy-60}" x2="{cx-60}" y2="{cy+60}" stroke="{PNK}" stroke-width="24" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "寄付した1万円のうち", 84, "8,000円を所得から引ける", 76)
    for k in range(3):
        f = ((t * 0.9 + k / 3) % 1.0)
        out += grp(300, 560 + 150 * f, 1 - 0.5 * f, coin(300, 560 + 150 * f, 40), op=clamp(1.6 - 1.8 * f))
    out += grp(300, 840, pop(t, 0.15), box(300, 840))
    t0 = 0.5 * T
    p = prog(t, t0, 1.0)
    bx, top, bh = 650, 600, 380
    cut = 90 * p
    out += grp(760, 790, pop(t, 0.3), f'<rect x="{bx}" y="{top}" width="220" height="{bh}" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
               f'<rect x="{bx+4}" y="{top+4+cut:.1f}" width="212" height="{bh-8-cut:.1f}" rx="10" fill="{GLD}"/>' + txt(760, 860, "所得", 76))
    out += grp(760, 570, pop(t, t0 + 0.9), pill(760, 570, "−8,000円", 48, 290, PNK))
    return out


def d1(t, T):
    out = head(t, "計算はかんたん", 84, "寄付の合計−2,000円", 88)
    x0, y, w, h = 140, 640, 800, 120
    t1, t2 = 0.25 * T, 0.58 * T
    out += grp(540, 585, pop(t, 0.15), txt(540, 605, "寄付 10,000円", 56))
    out += grp(540, y + 60, pop(t, 0.2), f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>')
    out += grp(x0 + 480, y + 60, pop(t, t1 + 0.4), txt(x0 + 480, y + 86, "8,000円", 76, WHT))
    a = prog(t, t1, 0.5)
    if a > 0:
        out += f'<rect x="{x0+4}" y="{y+4}" width="{156*a:.1f}" height="{h-8}" rx="8" fill="{GRY}"/>'
        out += grp(x0 + 80, y + 60, pop(t, t1 + 0.3, 0.25), txt(x0 + 80, y + 76, "2,000", 44))
    out += grp(620, 800, pop(t, t1 + 0.6), pill(620, 800, "これを所得から引く", 42, 480))
    no = card(150, 860, 780, 120, txt(480, 940, "税金が8,000円へる", 58))
    out += grp(540, 920, pop(t, t2), no)
    out += cross(845, 920, 0.6 * pop(t, t2 + 0.5, 0.3))
    return out


def d2(t, T):
    out = head(t, "対象の寄付先は", 84, "決まっている", 120)
    cards = (("国・自治体", 100, 545), ("認定NPO法人", 560, 545), ("公益法人", 100, 775), ("社会福祉法人", 560, 775))
    for k, (lab, x, y) in enumerate(cards):
        ic = (hall(x + 28, y + 30), heart(x + 92, y + 100, 46), star(x + 92, y + 102, 62), icon("house", x + 28, y + 30))[k]
        out += grp(x + 210, y + 102, pop(t, 0.2 + k * 0.17 * T), card(x, y, 420, 205, ic + txt(x + 295, y + 120, lab, 36)))
    return out


def d3(t, T):
    out = head(t, "認定NPO法人などは", 84, "税金から引く方法も", 96)
    out += grp(540, 580, pop(t, 0.15), pill(540, 580, "1万円を寄付したら", 44, 480))
    t2 = 0.45 * T
    left = card(100, 650, 420, 320, txt(310, 730, "所得から引く", 50) + txt(310, 860, "8,000円", 88))
    out += grp(310, 810, pop(t, 0.3), left)
    val = int(round(3200 * prog(t, t2 + 0.3, 0.8) / 100) * 100)
    right = (card(560, 650, 420, 320) + f'<rect x="560" y="650" width="420" height="110" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
             + txt(770, 724, "税金から引く", 50, WHT) + txt(770, 868, f"{val:,}円", 88, PNK) + txt(770, 936, "(寄付−2,000円)×40%", 34))
    out += grp(770, 810, pop(t, t2) * (1 + 0.02 * math.sin(t * 9)), right)
    return out


def d4(t, T):
    out = head(t, "必要なのは", 84, "確定申告と領収書", 104)
    doc = card(110, 600, 240, 290) + f'<rect x="110" y="600" width="240" height="64" rx="20" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(230, 647, "確定申告", 42, WHT)
    for k in range(3):
        doc += f'<line x1="142" y1="{712+k*52}" x2="{318 - 40 * (k == 2)}" y2="{712+k*52}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(230, 745, pop(t, 0.2), doc, rot=3 * math.sin(t * 3))
    out += grp(510, 745, pop(t, 0.25 * T), receipt(510, 745 - 10 * abs(math.sin(t * 5))), rot=-3 * math.sin(t * 3))
    t2 = 0.52 * T
    cal = (card(680, 590, 290, 320) + f'<rect x="680" y="590" width="290" height="80" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
           + txt(825, 648, "12月", 52, WHT) + txt(825, 850, "31", 170))
    out += grp(825, 750, pop(t, t2) * (1 + 0.03 * math.sin(t * 9)), cal)
    return out + grp(825, 955, pop(t, t2 + 0.4), pill(825, 955, "ここまでが今年分", 36, 330))


def d5(t, T):
    out = head(t, "寄付の領収書は", 84, "捨てずにとっておく", 96)
    p = prog(t, 0.2 * T, 0.9)
    out += f'<path d="M330 640 L470 640 L500 680 L750 680 L750 850 L330 850 Z" fill="#C98A2B" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    ry = 560 + 130 * p
    out += grp(540, ry, 0.8, receipt(540, ry), rot=-8 * (1 - p))
    out += f'<path d="M310 850 L350 720 L770 720 L750 850 Z" fill="{GLD}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    out += heart(540, 786 + 4 * math.sin(t * 6), 30)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["寄付で、税金が軽くなる制度があります。", "1万円なら、8,000円を所得から引けます。"], cap="寄附金控除というしくみ", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.5", "drop"), ("f0.5+0.9", "ding")]),
    dict(narr=["寄付の合計から、2,000円を引いた額。", "税金が8,000円へるわけではありません。"], cap="所得から引くしくみ",
         note="※寄付の合計は所得の40%が上限", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.25", "tick"), ("f0.25+0.6", "pop"), ("f0.58", "pop"), ("f0.58+0.5", "drop")]),
    dict(narr=["対象は、国や自治体、認定NPO法人などへの寄付だけ。"], cap="対象外の団体もある", draw=d2,
         sfx=[(0.0, "whoosh")] + [(f"f{k*0.17:.2f}+0.2", "pop") for k in range(4)]),
    dict(narr=["認定NPO法人などは、税金から引く方法も選べます。", "1万円なら、3,200円。"], cap="どちらかを選ぶ",
         note="※所得税額の25%が上限", draw=d3,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.45", "pop"), ("f0.45+1.1", "ding")]),
    dict(narr=["確定申告と、領収書が必要です。", "12月31日までの寄付が、今年分。"], cap="12月31日までが今年分", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.25", "pop"), ("f0.52", "ding")]),
    dict(narr=["領収書は、捨てずにとっておこう。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), ("f0.2", "swish"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v071_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v071_kifu.mp4")
