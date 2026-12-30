"""#148 小規模宅地等の特例（実家の土地の評価が80%減）
国税庁 タックスアンサー No.4124 相続した事業の用や居住の用の宅地等の価額の特例（小規模宅地等の特例）（令和8年4月1日現在法令等）:
・相続開始の直前に被相続人等の事業用・居住用だった宅地等のうち一定の面積までの部分は、相続税の課税価格に算入すべき価額を減額する。
・特定居住用宅地等：限度面積330㎡・減額割合80%。（特定事業用400㎡・80%／貸付事業用200㎡・50%）
・被相続人の居住用の宅地等：配偶者は取得者ごとの要件なし。同居していた親族は、相続開始の直前から申告期限まで
  引き続きその建物に居住し、かつ、その宅地等を申告期限まで有していること。それ以外の親族は(1)〜(6)すべての要件。
・相続税の申告書に、この特例を受けようとする旨を記載し、計算の明細書や遺産分割協議書の写しなど一定の書類を添付する。
・計算例（この動画の仮定）：評価額5,000万円・330㎡以下の居住用宅地 → 5,000万円×80%＝4,000万円を減額 → 1,000万円で計算。
Sources (fetched 2026-12-30 JST):
国税庁 No.4124 https://www.nta.go.jp/taxes/shiraberu/taxanswer/sozoku/4124.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

BRN, GRY, SKIN = "#C89B6A", "#D8D8D8", "#FFD9B0"


def home(cx, base, s=1.0, rot=0.0):
    """icon('house') scaled around its foot (cx, base)."""
    return grp(cx, base, s, icon("house", cx - 65, base - 140), rot=rot)


def person(cx, cy, col):
    return (f'<path d="M{cx-52} {cy+80} Q{cx-52} {cy+8} {cx} {cy+8} Q{cx+52} {cy+8} {cx+52} {cy+80} Z" fill="{col}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy-30}" r="36" fill="{SKIN}" stroke="{BLK}" stroke-width="6"/>')


def check(cx, cy, p, r=30):
    if p <= 0:
        return ""
    a, b = clamp(p / 0.4), clamp((p - 0.4) / 0.6)
    d = f'M{cx-r} {cy} L{cx-r+r*0.7*a:.1f} {cy+r*0.7*a:.1f}'
    if b > 0:
        d += f' L{cx-r*0.3+r*1.4*b:.1f} {cy+r*0.7-r*1.5*b:.1f}'
    return f'<path d="{d}" fill="none" stroke="{GRN}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'


def d0(t, T):
    out = head(t, "実家の土地 相続税では", 76, "評価が8割引き", 120)
    land = f'<rect x="150" y="880" width="780" height="90" rx="12" fill="{BRN}" stroke="{BLK}" stroke-width="8"/>' + txt(540, 945, "土地", 56, BLK)
    out += grp(540, 925, pop(t, 0.05), land)
    out += home(400, 882, 2.1 * pop(t, 0.12), 2 * math.sin(t * 3))
    t1 = 0.45 * T
    st = f'<circle cx="760" cy="700" r="135" fill="{PNK}" stroke="{BLK}" stroke-width="10"/>' + txt(760, 705, "80%", 100, WHT) + txt(760, 785, "減額", 60, WHT)
    s = pop(t, t1, 0.3)
    out += grp(760, 700, s * (1 + 0.6 * (1 - clamp((t - t1) / 0.3))) if s > 0 else 0, st, rot=-12)
    return out


def d1(t, T):
    out = head(t, "たとえば5,000万円が", 76, "1,000万円で計算", 108)
    t1 = 0.45 * T
    p = prog(t, t1, 1.0)
    for k in range(5):
        y = 900 - k * 82
        s = pop(t, 0.05 + k * 0.08, 0.25)
        if k == 0:
            out += grp(290, y + 36, s, f'<rect x="150" y="{y}" width="280" height="72" rx="10" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>' + txt(290, y + 52, "1,000万", 44, BLK))
        else:
            dx = (220 + k * 30) * p * (1 if k % 2 else -1) * 0.25
            dy = -60 * math.sin(math.pi * p) + 40 * p
            out += grp(290 + dx, y + 36 + dy, s, f'<rect x="{150+dx:.1f}" y="{y+dy:.1f}" width="280" height="72" rx="10" fill="{PNK if p > 0 else GLD}" stroke="{BLK}" stroke-width="7"/>'
                       + txt(290 + dx, y + 52 + dy, "1,000万", 44, WHT if p > 0 else BLK), op=1 - p)
    val = int(round(5000 - 4000 * p))
    out += grp(700, 700, pop(t, 0.2), txt(700, 730, f"{val:,}", 150, PNK if p >= 1 else BLK) + txt(700, 840, "万円", 90, PNK if p >= 1 else BLK))
    out += grp(700, 940, pop(t, t1 + 1.0), pill(700, 940, "4,000万円 減額", 44, 440, PNK))
    return out


def d2(t, T):
    out = head(t, "対象になる広さは", 80, "330㎡まで", 136)
    x0, x1, lim = 130, 950, 700
    out += grp(540, 760, pop(t, 0.1), f'<rect x="{x0}" y="590" width="{x1-x0}" height="340" rx="12" fill="{GRY}" stroke="{BLK}" stroke-width="8"/>')
    p = prog(t, 0.25 * T, 1.2)
    w = (lim - x0) * p
    if w > 8:
        out += f'<rect x="{x0+4}" y="594" width="{w-4:.1f}" height="332" rx="8" fill="{GRN}"/>'
    out += home(280, 880, 1.4 * pop(t, 0.2), 0)
    out += grp(lim, 760, pop(t, 0.25 * T + 1.1), f'<line x1="{lim}" y1="560" x2="{lim}" y2="960" stroke="{PNK}" stroke-width="10" stroke-dasharray="24 14"/>')
    out += grp(540, 660, pop(t, 0.25 * T + 1.2) * (1 + 0.03 * math.sin(t * 8)), pill(540, 660, "330㎡", 60, 280, PNK))
    out += grp(825, 800, pop(t, 0.7 * T), txt(825, 790, "こえた分は", 38, BLK) + txt(825, 840, "対象外", 46, BLK))
    out += grp(540, 975, pop(t, 0.3), txt(540, 990, "土地を上から見た図", 34, BLK))
    return out


def d3(t, T):
    out = head(t, "使えるのは", 76, "配偶者や同居の親族", 96)
    rows = (("配偶者", "条件なし", RED, 0.08 * T), ("同居の親族", "期限まで住んで持つ", BLU, 0.45 * T))
    for k, (lab, sub, col, t0) in enumerate(rows):
        y = 545 + k * 200
        bob = 5 * math.sin(t * 4 + k * 2)
        inner = person(210, y + 88 + bob, col) + txt(300, y + 82, lab, 62, BLK, "start") + txt(300, y + 145, sub, 40, PNK, "start")
        out += grp(540, y + 90, pop(t, t0), card(110, y, 860, 180, inner))
        out += check(895, y + 85, prog(t, t0 + 0.5, 0.4), 30)
    out += grp(540, 958, pop(t, 0.8 * T), pill(540, 958, "別居の親族は 条件が多い", 40, 600))
    return out


def d4(t, T):
    out = head(t, "ただし自動ではない", 84, "申告書に書いて出す", 96)
    sheet = f'<rect x="130" y="550" width="420" height="440" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(340, 625, "相続税の申告書", 46, BLK)
    out += grp(340, 770, pop(t, 0.1), sheet)
    for k in range(4):
        tk = 0.2 * T + k * 0.3
        w = (340 if k < 3 else 200) * prog(t, tk, 0.4)
        if w > 4:
            out += f'<line x1="170" y1="{700+k*70}" x2="{170+w:.1f}" y2="{700+k*70}" stroke="{PNK if k == 3 else GRY}" stroke-width="16" stroke-linecap="round"/>'
    pw = 170 + 340 * prog(t, 0.2 * T + 0.9, 0.4) * 0.59 if t > 0.2 * T + 0.9 else None
    if pw:
        out += grp(pw, 910, 1, f'<polygon points="{pw},{910} {pw+26},{850} {pw+52},{866}" fill="{BLK}"/><rect x="{pw+22}" y="760" width="34" height="100" fill="{BLU}" stroke="{BLK}" stroke-width="5" transform="rotate(24 {pw+39} 860)"/>')
    t1 = 0.6 * T
    out += grp(770, 660, pop(t, t1) * (1 + 0.03 * math.sin(t * 8)), pill(770, 660, "特例を使うと書く", 40, 400, PNK))
    out += grp(770, 830, pop(t, t1 + 0.4), card(590, 750, 360, 190, txt(770, 825, "書類も", 50, BLK) + txt(770, 895, "いっしょに出す", 46, BLK)))
    return out


def d5(t, T):
    out = head(t, "実家の土地には", 80, "8割引きの特例がある", 88)
    out += f'<rect x="250" y="800" width="580" height="34" rx="12" fill="{BRN}" stroke="{BLK}" stroke-width="7"/>'
    out += home(430, 802, 1.5 * pop(t, 0.15), 4 * math.sin(t * 4))
    out += grp(690, 670, pop(t, 0.35) * (1 + 0.05 * math.sin(t * 8)), f'<circle cx="690" cy="670" r="92" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(690, 695, "80%", 72, WHT), rot=-10)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["親が住んでいた実家の土地。", "相続税では、評価が8割引きになることがあります。"], cap="小規模宅地等の特例", note="※330㎡まで・条件あり", draw=d0,
         sfx=[(0.0, "whoosh"), (0.12, "pop"), ("f0.45", "drop"), ("f0.45+0.3", "ding")]),
    dict(narr=["たとえば、5,000万円の土地が、1,000万円として計算されます。"], cap="80%を引いて計算", note="※評価額5,000万円・330㎡以下の例", draw=d1,
         sfx=[(0.0, "whoosh"), (0.1, "tick"), (0.3, "tick"), ("f0.45", "swish"), ("f0.45+1.0", "ding")]),
    dict(narr=["対象は、住んでいた家の土地の、330平方メートルまで。"], cap="広さに上限がある", note="※特定居住用宅地等の場合", draw=d2,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.25", "swish"), ("f0.25+1.2", "ding")]),
    dict(narr=["使えるのは、配偶者や、同居の親族など。", "同居なら、申告期限まで、住んで持ち続けること。"], cap="だれでも使えるわけじゃない", csize=58, draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.08", "pop"), ("f0.45", "pop"), ("f0.8", "pop")]),
    dict(narr=["ただし、自動ではありません。", "相続税の申告書に書いて、出す必要があります。"], cap="申告しないと使えない", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.2", "tick"), ("f0.6", "pop"), ("f0.6+0.4", "pop")]),
    dict(narr=["実家の土地には、8割引きの特例。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v148_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v148_shokibotakuchi.mp4")
