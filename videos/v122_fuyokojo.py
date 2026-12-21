"""#122 子どもの扶養控除（所得税）
控除対象扶養親族＝その年12月31日現在の年齢が16歳以上の扶養親族（16歳未満は扶養控除の対象外）。
控除額：一般の控除対象扶養親族 38万円／特定扶養親族（19歳以上23歳未満）63万円／老人扶養親族 48万円・同居老親等 58万円（#072で説明済み）。
扶養親族の所得要件（令和8年分）：合計所得金額62万円以下（給与のみなら収入136万円以下）。生計を一にしていること。
会社員は「扶養控除等申告書」を会社に出して年末調整で受ける。
控除は「所得」から引くもの。例：所得税率10%の人 → 63万円×10%＝所得税 約6万3千円（復興特別所得税を除く目安）。
Sources (fetched 2026-12-21):
国税庁 No.1180 扶養控除 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1180.htm
国税庁 令和8年分 年末調整のしかた（扶養控除等申告書を提出して受けられる控除） https://www.nta.go.jp/publication/pamph/gensen/nencho2026/pdf/302.pdf
国税庁 No.2260 所得税の税率 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2260.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN = "#FFD9B0"
GRY = "#C9CDD2"


def student(cx, cy, t, s=1.0):
    """A young person with a square study cap (original simple shape)."""
    sw = 4 * math.sin(t * 4)
    g = (f'<path d="M{cx-66} {cy+110} L{cx-66} {cy+50} Q{cx-66} {cy+6} {cx} {cy+4} Q{cx+66} {cy+6} {cx+66} {cy+50} L{cx+66} {cy+110} Z" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-44}" r="56" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-20}" cy="{cy-44}" r="6" fill="{BLK}"/><circle cx="{cx+20}" cy="{cy-44}" r="6" fill="{BLK}"/>'
         f'<path d="M{cx-18} {cy-20} Q{cx} {cy-4} {cx+18} {cy-20}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
         f'<polygon points="{cx-78},{cy-96} {cx},{cy-128} {cx+78},{cy-96} {cx},{cy-66}" fill="{BLK}"/>'
         f'<line x1="{cx+60}" y1="{cy-94}" x2="{cx+64}" y2="{cy-50}" stroke="{GLD}" stroke-width="6" stroke-linecap="round"/>')
    return grp(cx, cy, s, g, rot=sw)


def d0(t, T):
    out = head(t, "19〜22歳の子がいると", 80, "所得から63万円引ける", 88)
    out += student(230, 790 - 8 * abs(math.sin(t * 5)), t, pop(t, 0.2))
    # income block: a 63万円 slice comes off the top
    p = prog(t, 0.45 * T, 0.8)
    x, w = 470, 360
    blk = (f'<rect x="{x}" y="700" width="{w}" height="280" rx="16" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>' + txt(x + w / 2, 870, "所得", 80))
    out += grp(x + w / 2, 840, pop(t, 0.3), blk)
    sx, sy = x + 150 * p, 590 - 30 * math.sin(math.pi * p)
    sl = (f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{w}" height="104" rx="16" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(sx + w / 2, sy + 76, "63万円", 68, WHT))
    out += grp(x + w / 2, 640, pop(t, 0.35), sl, rot=8 * p)
    return out


def d1(t, T):
    out = head(t, "年齢で金額が変わる", 80, "16歳から対象", 120)
    out += f'<line x1="100" y1="904" x2="980" y2="904" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    bars = (("〜15歳", 0, "対象外", GRY, 0.08), ("16〜18歳", 38, "38万円", BLU, 0.3), ("19〜22歳", 63, "63万円", PNK, 0.55), ("23〜69歳", 38, "38万円", BLU, 0.8))
    for k, (age, v, lab, col, f) in enumerate(bars):
        t0 = f * T
        cx = 205 + k * 222
        h = max(10, v * 4.4) * prog(t, t0, 0.45)
        if h > 0:
            out += f'<rect x="{cx-85}" y="{900-h:.1f}" width="170" height="{h:.1f}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="6"/>'
        boost = 1 + (0.08 * math.sin(t * 9) if k == 2 else 0)
        out += grp(cx, 900 - max(10, v * 4.4) - 36, pop(t, t0 + 0.35, 0.3) * boost, txt(cx, 900 - max(10, v * 4.4) - 20, lab, 50 if k == 2 else 44, PNK if k == 2 else BLK))
        out += grp(cx, 955, pop(t, 0.15 + k * 0.08, 0.3), txt(cx, 968, age, 38))
    return out


def d2(t, T):
    out = head(t, "年齢を見る日は", 80, "12月31日", 150)
    cal = (f'<rect x="120" y="590" width="360" height="390" rx="22" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
           f'<path d="M120 690 L120 612 Q120 590 142 590 L458 590 Q480 590 480 612 L480 690 Z" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
           f'<rect x="200" y="556" width="22" height="66" rx="10" fill="{BLK}"/><rect x="378" y="556" width="22" height="66" rx="10" fill="{BLK}"/>'
           + txt(300, 668, "12月", 60, WHT) + txt(300, 900, "31", 210))
    out += grp(300, 780, pop(t, 0.2), cal, rot=3 * math.sin(t * 3))
    r = 150 + 12 * math.sin(t * 8)
    out += grp(300, 830, pop(t, 0.6), f'<circle cx="300" cy="830" r="{r:.1f}" fill="none" stroke="{RED}" stroke-width="12" stroke-dasharray="30 18"/>', rot=t * 40)
    # age counter flips 15 -> 16
    tf = 0.55 * T
    p = prog(t, tf, 0.4)
    out += student(760, 700, t, 0.8 * pop(t, 0.35))
    out += grp(760, 890, pop(t, 0.45) * (1 - p), txt(760, 920, "15歳", 96), op=1 - p)
    out += grp(760, 890, pop(t, tf, 0.4), pill(760, 890, "16歳", 84, 300, PNK))
    return out


def d3(t, T):
    out = head(t, "子どもの収入にも", 80, "上限がある", 130)
    x, y, w, h = 130, 640, 820, 110
    lim = 0.8  # the 136万円 line sits at 80% of the meter
    fill = lim * w * prog(t, 0.3 * T, 1.2)
    out += grp(540, 695, pop(t, 0.2), f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
               + (f'<rect x="{x+4}" y="{y+4}" width="{max(0, fill-8):.1f}" height="{h-8}" rx="16" fill="{GRN}"/>' if fill > 16 else ""))
    out += grp(300, 590, pop(t, 0.25), txt(130, 606, "子のアルバイトの給料", 46, BLK, "start"))
    lx = x + lim * w
    out += grp(lx, 700, pop(t, 0.3 * T), f'<line x1="{lx}" y1="{y-26}" x2="{lx}" y2="{y+h+26}" stroke="{RED}" stroke-width="12" stroke-linecap="round" stroke-dasharray="20 14"/>')
    wob = 1 + 0.05 * math.sin(t * 9)
    out += grp(lx - 80, 860, pop(t, 0.3 * T + 1.2) * wob, pill(lx - 80, 860, "年136万円以下", 60, 520, PNK))
    out += grp(540, 965, pop(t, 0.3 * T + 1.5), txt(540, 980, "給料だけの場合", 40))
    return out


def d4(t, T):
    out = head(t, "税金が63万円", 90, "へるわけじゃない", 110)
    out += grp(290, 660, pop(t, 0.2), f'<rect x="120" y="580" width="340" height="160" rx="18" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(290, 688, "63万円", 80, WHT))
    out += grp(290, 790, pop(t, 0.3), txt(290, 805, "所得から引く", 42))
    out += grp(540, 660, pop(t, 0.3 * T), txt(540, 690, "×", 100))
    out += grp(790, 660, pop(t, 0.3 * T + 0.2), f'<rect x="640" y="580" width="300" height="160" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(790, 688, "10%", 90))
    out += grp(790, 790, pop(t, 0.3 * T + 0.3), txt(790, 805, "所得税の税率", 42))
    tr = 0.6 * T
    wob = 1 + 0.04 * math.sin(t * 9)
    out += grp(540, 915, pop(t, tr) * wob, pill(540, 915, "所得税 約6万3千円へる", 56, 760, BLK, YEL))
    return out


def d5(t, T):
    out = head(t, "年末調整の書類で", 80, "申告する", 130)
    rows = ""
    for k in range(3):
        y = 610 + k * 66
        rows += f'<rect x="270" y="{y}" width="330" height="26" rx="8" fill="{GRY}"/>'
        s = pop(t, 0.4 + k * 0.25, 0.3)
        rows += grp(700, y + 12, s, f'<path d="M676 {y+10} L694 {y+30} L730 {y-12}" fill="none" stroke="{GRN}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    sheet = card(230, 540, 620, 290, txt(540, 584, "扶養控除等申告書", 36) + rows)
    out += grp(540, 685, pop(t, 0.2), sheet, rot=1.5 * math.sin(t * 3))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["19さいから22さいの子がいると、所得から63万円引けます。"], cap="子どもの扶養控除", note="※所得税・その年の12月31日の年齢で判定", draw=d0,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "swish"), ("f0.45+0.8", "ding")]),
    dict(narr=["16さいからは38万円。", "19さいから22さいだけ、63万円です。"], cap="16歳未満は対象外", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.3", "tick"), ("f0.55", "ding"), ("f0.8", "tick")]),
    dict(narr=["年れいは、12月31日で見ます。"], cap="その年の12月31日で判定", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.55", "ding")]),
    dict(narr=["子どもの給料は、年136万円以下が条件です。"], cap="令和8年分のきまり", note="※合計所得金額62万円以下が条件", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.3", "drop"), ("f0.3+1.2", "ding")]),
    dict(narr=["ただし、へる税金は63万円ではありません。", "税率10パーセントなら、約6万3千円です。"], cap="へる税金は控除×税率", note="※所得税率10%の人の目安・復興税を除く", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "pop"), ("f0.6", "ding")]),
    dict(narr=["年末調整の書類で申告します。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.4, "tick"), (0.65, "tick"), (0.9, "tick"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v122_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v122_fuyokojo.mp4")
