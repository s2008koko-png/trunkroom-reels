"""#072 親を扶養に入れると — 70歳以上の親（老人扶養親族）は 同居58万円・別居48万円を所得から引ける。
Sources (fetched 2026-12-05, 令和8年4月1日現在法令等 / 令和8年分):
国税庁 No.1180 扶養控除 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1180.htm
国税庁 No.1180 扶養控除 Q&A（生計を一にする・兄弟で1人だけ・遺族年金） https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1180_qa.htm
国税庁 No.1182 高齢者を扶養している人が受けられる配偶者控除や扶養控除 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1182.htm
国税庁 令和8年分 年末調整のしかた（合計所得金額62万円以下・公的年金等のみ65歳以上172万円以下・同居老親等の定義）
  https://www.nta.go.jp/publication/pamph/gensen/nencho2026/pdf/105.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY, SKIN = "#BBBBBB", "#FFD9B0"


def elder(cx, cy, s=1.0):
    return grp(cx, cy, s, icon("old", cx - 65, cy - 78))


def face(cx, cy, r, old=False):
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SKIN}" stroke="{BLK}" stroke-width="6"/>'
    if old:
        g += f'<path d="M{cx-r} {cy-r*0.2} Q{cx} {cy-r*1.9} {cx+r} {cy-r*0.2} Q{cx} {cy-r*0.9} {cx-r} {cy-r*0.2} Z" fill="#DDD" stroke="{BLK}" stroke-width="5" stroke-linejoin="round"/>'
    else:
        g += f'<path d="M{cx-r} {cy-r*0.1} Q{cx} {cy-r*1.8} {cx+r} {cy-r*0.1} Q{cx} {cy-r*0.7} {cx-r} {cy-r*0.1} Z" fill="{BLK}"/>'
    g += f'<circle cx="{cx-r*0.35}" cy="{cy+r*0.15}" r="{r*0.11:.1f}" fill="{BLK}"/><circle cx="{cx+r*0.35}" cy="{cy+r*0.15}" r="{r*0.11:.1f}" fill="{BLK}"/>'
    return g


def house(cx, by, w, h, col):
    """House with its base line at y=by."""
    return (f'<rect x="{cx-w/2}" y="{by-h}" width="{w}" height="{h}" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
            f'<polygon points="{cx-w/2-18},{by-h+4} {cx},{by-h-w*0.4:.1f} {cx+w/2+18},{by-h+4}" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')


def person(cx, cy, col):
    """Standing figure, about 190px tall, centred on (cx, cy)."""
    return (f'<path d="M{cx-52} {cy+90} L{cx-52} {cy+20} Q{cx-52} {cy-22} {cx} {cy-22} Q{cx+52} {cy-22} {cx+52} {cy+20} L{cx+52} {cy+90} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            + face(cx, cy - 60, 38))


def cross(cx, cy, s):
    g = (f'<line x1="{cx-60}" y1="{cy-60}" x2="{cx+60}" y2="{cy+60}" stroke="{PNK}" stroke-width="24" stroke-linecap="round"/>'
         f'<line x1="{cx+60}" y1="{cy-60}" x2="{cx-60}" y2="{cy+60}" stroke="{PNK}" stroke-width="24" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "70歳以上の親を扶養すると", 72, "所得から最大58万円引ける", 72)
    out += elder(270, 740 - 12 * abs(math.sin(t * 4)), 1.9 * pop(t, 0.15))
    out += grp(270, 950, pop(t, 0.3), pill(270, 950, "70歳以上", 44, 270))
    t0 = 0.5 * T
    v = int(round(58 * prog(t, t0, 0.9)))
    out += grp(700, 630, pop(t, 0.3), pill(700, 630, "所得から引ける額", 44, 440))
    out += grp(700, 820, pop(t, t0) * (1 + 0.02 * math.sin(t * 9)), txt(700, 875, f"{v}万円", 150, PNK))
    return out


def d1(t, T):
    out = head(t, "いっしょに住んでいるかで", 72, "金額が変わる", 124)
    t2 = 0.48 * T
    left = (card(100, 560, 420, 425) + pill(310, 612, "同居", 44, 200) + house(310, 870, 230, 110, BLU)
            + face(268, 812, 34, True) + face(352, 812, 34) + txt(310, 962, "58万円", 76, PNK))
    out += grp(310, 772, pop(t, 0.2), left)
    right = (card(560, 560, 420, 425) + pill(770, 612, "別居", 44, 200) + house(680, 870, 120, 90, BLU) + house(860, 870, 120, 90, GRN)
             + face(680, 822, 27) + face(860, 822, 27, True)
             + f'<line x1="752" y1="840" x2="788" y2="840" stroke="{BLK}" stroke-width="7" stroke-dasharray="10 10"/>'
             + txt(770, 962, "48万円", 76, PNK))
    out += grp(770, 772, pop(t, t2), right)
    return out


def d2(t, T):
    out = head(t, "はなれて住んでいても", 84, "仕送りしていればOK", 88)
    out += grp(230, 800, pop(t, 0.15), house(230, 890, 200, 130, BLU) + face(230, 820, 40))
    out += grp(850, 800, pop(t, 0.3), house(850, 890, 200, 130, GRN) + face(850, 820, 40, True))
    out += grp(230, 950, pop(t, 0.25), pill(230, 950, "自分", 42, 200))
    out += grp(850, 950, pop(t, 0.4), pill(850, 950, "親", 42, 200))
    if t > 0.25 * T:
        for k in range(3):
            f = ((t - 0.25 * T) * 0.6 + k / 3) % 1.0
            out += grp(0, 0, 1, coin(250 + 580 * f, 640 - 70 * math.sin(math.pi * f), 34), op=clamp(4 * f) * clamp(4 * (1 - f)))
    out += grp(540, 800, pop(t, 0.45 * T), pill(540, 800, "生活費", 46, 230, PNK))
    return out


def d3(t, T):
    out = head(t, "親の収入にも条件あり", 84, "年金だけなら172万円以下", 74)
    out += grp(540, 585, pop(t, 0.15), pill(540, 585, "親の所得62万円以下", 44, 520))
    x0, w, y, h = 120, 840, 690, 90
    xt = x0 + w * 172 / 250
    bar = (f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="14" fill="{GRY}" stroke="{BLK}" stroke-width="8"/>'
           f'<rect x="{x0+4}" y="{y+4}" width="{xt-x0-4:.1f}" height="{h-8}" rx="10" fill="{GRN}"/>'
           f'<line x1="{xt:.1f}" y1="{y-22}" x2="{xt:.1f}" y2="{y+h+22}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
           + txt((x0 + xt) / 2, y + 62, "対象", 50, WHT) + txt((xt + x0 + w) / 2, y + 62, "対象外", 46, BLK))
    out += grp(540, y + 45, pop(t, 0.3), bar)
    t1 = 0.5 * T
    out += grp(xt, 860, pop(t, t1), pill(xt, 860, "年172万円", 46, 300, PNK))
    p = prog(t, t1 + 0.3, 1.0)
    px = x0 + 40 + (w * 150 / 250 - 40) * p
    if t > t1 + 0.3:
        out += f'<polygon points="{px-26:.1f},{y-58} {px+26:.1f},{y-58} {px:.1f},{y-14}" fill="{PNK}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
    out += grp(540, 960, pop(t, t1 + 1.3), txt(540, 978, "年金が年150万円なら対象", 50))
    return out


def d4(t, T):
    out = head(t, "きょうだいで親を見ていても", 66, "使えるのは1人だけ", 100)
    out += elder(540, 690 - 8 * abs(math.sin(t * 4)), 1.5 * pop(t, 0.15))
    for k, (cx, col) in enumerate(((230, BLU), (850, GRN))):
        out += grp(cx, 740, pop(t, 0.3 + k * 0.2), person(cx, 740, col))
        x1, x2 = (cx + 70, 430) if k == 0 else (cx - 70, 650)
        out += grp(540, 700, pop(t, 0.5 + k * 0.2, 0.25), f'<line x1="{x1}" y1="720" x2="{x2}" y2="700" stroke="{BLK}" stroke-width="8" stroke-dasharray="14 12" stroke-linecap="round"/>')
    t2 = 0.5 * T
    out += grp(230, 925, pop(t, t2), f'<circle cx="230" cy="925" r="50" fill="none" stroke="{GRN}" stroke-width="24"/>')
    out += cross(850, 925, 0.8 * pop(t, t2 + 0.5))
    out += grp(540, 930, pop(t, t2 + 0.9), pill(540, 930, "どちらか1人", 42, 300))
    return out


def d5(t, T):
    out = head(t, "親を扶養しているなら", 84, "年末調整で申告", 116)
    doc = card(250, 555, 250, 290) + f'<rect x="250" y="555" width="250" height="64" rx="20" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(375, 602, "年末調整", 42, WHT)
    for k in range(3):
        doc += f'<line x1="282" y1="{668+k*52}" x2="{468 - 50 * (k == 2)}" y2="{668+k*52}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(375, 700, pop(t, 0.2), doc, rot=3 * math.sin(t * 3))
    out += elder(720, 700 - 14 * abs(math.sin(t * 5)), 1.5 * pop(t, 0.3))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["70歳以上の親を、扶養している人。", "所得から、最大58万円を引けます。"], cap="親を扶養に入れると", note="※税金が58万円へるわけではありません", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.5", "tick"), ("f0.5+0.9", "ding")]),
    dict(narr=["いっしょに住んでいれば、58万円。", "別々に住んでいても、48万円。"], cap="同居58万円・別居48万円", note="※58万円は自分か配偶者の父母・祖父母", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.48", "pop")]),
    dict(narr=["はなれていても、生活費をいつも送っていれば、対象です。"], cap="仕送りしていれば対象", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.25", "tick"), ("f0.45", "ding")]),
    dict(narr=["条件は、親の所得が62万円以下。", "年金だけなら、ねん172万円以下です。"], cap="年金だけなら年172万円", note="※令和8年分・65歳以上・遺族年金はのぞく", draw=d3,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.5", "pop"), ("f0.5+0.3", "swish"), ("f0.5+1.3", "ding")]),
    dict(narr=["ただし、きょうだいで親を見ていても、", "使えるのは、1人だけ。"], cap="使えるのは1人だけ", draw=d4,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), (0.5, "pop"), ("f0.5", "ding"), ("f0.5+0.5", "drop")]),
    dict(narr=["年末調整か、確定申告で手続きします。", "フォローして、学ぼう。"], cap="フォローして学ぼう", note="※12月31日の年齢と状況で決まる", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v072_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v072_oyafuyo.mp4")
