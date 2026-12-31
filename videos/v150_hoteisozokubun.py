"""#150 法定相続分（遺産の分け方の法律の目安）
国税庁 No.4132 相続人の範囲と法定相続分［令和8年4月1日現在法令等］:
・死亡した人の配偶者は常に相続人。配偶者以外は 第1順位＝子供／第2順位＝直系尊属（父母や祖父母など）／第3順位＝兄弟姉妹。
・法定相続分：配偶者と子供＝配偶者2分の1・子供（2人以上のときは全員で）2分の1
  配偶者と直系尊属＝配偶者3分の2・直系尊属3分の1／配偶者と兄弟姉妹＝配偶者4分の3・兄弟姉妹4分の1
・子供、直系尊属、兄弟姉妹がそれぞれ2人以上いるときは、原則として均等に分ける。
・法定相続分は、相続人の間で遺産分割の合意ができなかったときの遺産の持分であり、
  必ずこの相続分で遺産の分割をしなければならないわけではない。
Sources (fetched 2026-12-31 JST):
国税庁 No.4132 https://www.nta.go.jp/taxes/shiraberu/taxanswer/sozoku/4132.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

LBL, SKIN = "#9CC8FF", "#FFD9B0"
NOTE = "※民法の法定相続分"
PCX, PCY, PR = 320, 765, 205


def wedge(cx, cy, r, a0, a1, col):
    """Pie wedge from fraction a0 to a1 of the circle (0 = top, clockwise)."""
    if a1 - a0 <= 0.002:
        return ""
    if a1 - a0 >= 0.998:
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'
    p = lambda a: (cx + r * math.sin(2 * math.pi * a), cy - r * math.cos(2 * math.pi * a))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return (f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 {1 if a1 - a0 > 0.5 else 0} 1 {x1:.1f} {y1:.1f} Z" '
            f'fill="{col}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>')


def pie(cx, cy, r, segs, base=GLD):
    out, a = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{base}"/>', 0.0
    for f, col in segs:
        out += wedge(cx, cy, r, a, a + f, col)
        a += f
    return out + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLK}" stroke-width="9"/>'


def legend(t, t0, k, lab, col, frac, fcol=BLK):
    y = 625 + k * 205
    return (grp(760, y, pop(t, t0), pill(760, y, lab, 50, 380, col))
            + grp(760, y + 85, pop(t, t0 + 0.2) * (1 + 0.03 * math.sin(t * 8)), txt(760, y + 118, frac, 84, fcol)))


def moving(t, T, f0, f1, ocol, olab, sp, ot):
    """Spouse share grows from f0 to f1; the other side shrinks."""
    t1 = 0.4 * T
    f = f0 + (f1 - f0) * prog(t, t1, 0.9)
    out = grp(PCX, PCY, pop(t, 0.1), pie(PCX, PCY, PR, [(f, PNK), (1 - f, ocol)]))
    return out + legend(t, t1 + 0.6, 0, "配偶者", PNK, sp, PNK) + legend(t, 0.25, 1, olab, ocol, ot if t > t1 + 0.9 else "？")


def d0(t, T):
    out = head(t, "夫や妻の遺産 法律の目安", 72, "配偶者は2分の1", 108)
    t1 = 0.5 * T
    p = prog(t, t1, 0.9)
    body = pie(PCX, PCY, PR, [(0.5 * p, PNK), (1 - p, GLD), (0.5 * p, BLU)])
    if p < 0.05:
        body += txt(PCX, PCY + 28, "遺産", 80)
    out += grp(PCX, PCY, pop(t, 0.1), body)
    return out + legend(t, t1 + 0.5, 0, "配偶者", PNK, "2分の1", PNK) + legend(t, t1 + 0.8, 1, "子ども", BLU, "2分の1")


def d1(t, T):
    out = head(t, "子どもが2人なら", 84, "4分の1ずつ", 124)
    t1 = 0.45 * T
    q = prog(t, t1, 0.5)
    segs = [(0.5, PNK), (0.25, BLU), (0.25, LBL if q > 0 else BLU)]
    body = pie(PCX, PCY, PR, segs)
    out += grp(PCX, PCY, pop(t, 0.1), body)
    for k, a in enumerate((0.625, 0.875)):
        x, y = PCX + 120 * math.sin(2 * math.pi * a), PCY - 120 * math.cos(2 * math.pi * a)
        out += grp(x, y, pop(t, t1 + 0.3 + k * 0.25), f'<circle cx="{x:.1f}" cy="{y:.1f}" r="34" fill="{SKIN}" stroke="{BLK}" stroke-width="6"/>'
                   f'<circle cx="{x-11:.1f}" cy="{y-3:.1f}" r="5" fill="{BLK}"/><circle cx="{x+11:.1f}" cy="{y-3:.1f}" r="5" fill="{BLK}"/>')
    return out + legend(t, 0.2, 0, "配偶者", PNK, "2分の1", PNK) + legend(t, t1 + 0.3, 1, "子ども2人", BLU, "4分の1ずつ" if t > t1 + 0.3 else "")


def d2(t, T):
    return head(t, "子がなく 親がいるとき", 78, "配偶者は3分の2", 108) + moving(t, T, 0.5, 2 / 3, GRN, "親", "3分の2", "3分の1")


def d3(t, T):
    return head(t, "子も親もいないとき", 84, "配偶者は4分の3", 108) + moving(t, T, 2 / 3, 0.75, RED, "きょうだい", "4分の3", "4分の1")


def person(cx, cy, col):
    return (f'<path d="M{cx-70} {cy+120} Q{cx-70} {cy+40} {cx} {cy+40} Q{cx+70} {cy+40} {cx+70} {cy+120} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="50" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>'
            f'<circle cx="{cx-16}" cy="{cy-4}" r="6" fill="{BLK}"/><circle cx="{cx+16}" cy="{cy-4}" r="6" fill="{BLK}"/>'
            f'<path d="M{cx-14} {cy+18} Q{cx} {cy+30} {cx+14} {cy+18}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')


def d4(t, T):
    out = head(t, "ただし これは目安", 84, "話し合いで決めてよい", 90)
    for k, (cx, col) in enumerate(((240, PNK), (540, BLU), (840, GRN))):
        cy = 730 - 10 * abs(math.sin(t * 4 + k * 1.3))
        out += grp(cx, cy, pop(t, 0.1 + k * 0.12), person(cx, cy, col))
        on = int(t / 0.7) % 3 == k
        b = (f'<ellipse cx="{cx}" cy="610" rx="78" ry="46" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
             f'<polygon points="{cx-14},650 {cx+14},650 {cx},674" fill="{WHT}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<rect x="{cx-20}" y="640" width="40" height="12" fill="{WHT}"/>' + txt(cx, 628, "・・・", 44))
        out += grp(cx, 620, pop(t % 0.7, 0.0, 0.25) if on and t > 0.5 else 0, b)
    return out + grp(540, 930, pop(t, 0.5 * T) * (1 + 0.03 * math.sin(t * 8)), pill(540, 930, "必ずこの通りでなくてよい", 52, 740, PNK))


def d5(t, T):
    out = head(t, "配偶者はいつも相続人", 84, "相手で割合が変わる", 98)
    for k, (f, col, lab) in enumerate(((0.5, BLU, "子ども"), (2 / 3, GRN, "親"), (0.75, RED, "きょうだい"))):
        cx, t0 = 220 + k * 320, 0.15 + k * 0.2
        f2 = f * prog(t, t0, 0.6)
        out += grp(cx, 730, pop(t, t0), pie(cx, 730, 100, [(f2, PNK), (1 - f2, col)]))
        out += grp(cx, 580, pop(t, t0 + 0.1), txt(cx, 596, lab, 46))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["夫や妻が亡くなったとき、遺産の分け方には、法律の目安があります。", "子どもがいれば、配偶者は2ぶんの1。"], cap="配偶者と子で半分ずつ", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.5", "swish"), ("f0.5+0.9", "ding")]),
    dict(narr=["残りの2ぶんの1は、子どもの分。", "2人いれば、同じだけ分けて、4ぶんの1ずつ。"], cap="子ども2人なら4分の1ずつ", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "tick"), ("f0.45+0.3", "pop"), ("f0.45+0.55", "pop")]),
    dict(narr=["子どもがいなくて、親がいるなら、配偶者は3ぶんの2。"], cap="親となら配偶者3分の2", draw=d2,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), ("f0.4", "swish"), ("f0.4+0.9", "ding")]),
    dict(narr=["子どもも親もいなくて、きょうだいがいるなら、配偶者は4ぶんの3。"], cap="きょうだいとなら4分の3", draw=d3,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), ("f0.4", "swish"), ("f0.4+0.9", "ding")]),
    dict(narr=["ただし、これは、話し合いがまとまらないときの目安。", "必ずこの通りに分ける決まりでは、ありません。"], cap="話し合いで決めてもよい", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), (0.7, "tick"), (1.4, "tick"), ("f0.5", "ding")]),
    dict(narr=["配偶者は、いつも相続人。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.35, "pop"), (0.55, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v150_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v150_hoteisozokubun.mp4")
