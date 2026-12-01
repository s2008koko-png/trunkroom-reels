"""#062 出産手当金 — 産休で給料が出ないとき 健康保険から約3分の2（産前42日＋産後56日）.
Sources (fetched 2026-12-01):
  協会けんぽ 出産手当金 https://www.kyoukaikenpo.or.jp/benefit/childbirth/001/index.html
  協会けんぽ よくあるご質問 出産で会社を休んだとき https://www.kyoukaikenpo.or.jp/g6/cat620/r311/
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

NOTE = "※協会けんぽの出産手当金のルール"


def ring(cx, cy, r, frac, col=PNK, w=70):
    c = 2 * math.pi * r
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{WHT}" stroke-width="{w}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="{c*frac:.1f} {c:.1f}" transform="rotate(-90 {cx} {cy})"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r+w/2}" fill="none" stroke="{BLK}" stroke-width="8"/><circle cx="{cx}" cy="{cy}" r="{r-w/2}" fill="none" stroke="{BLK}" stroke-width="8"/>')


def baby(cx, cy, s=1.0):
    b = (f'<circle cx="{cx}" cy="{cy}" r="56" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-8} {cy-56} Q{cx+6} {cy-84} {cx+22} {cy-62}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx-20}" cy="{cy-6}" r="6" fill="{BLK}"/><circle cx="{cx+20}" cy="{cy-6}" r="6" fill="{BLK}"/>'
         f'<circle cx="{cx-36}" cy="{cy+14}" r="10" fill="{PNK}" opacity="0.5"/><circle cx="{cx+36}" cy="{cy+14}" r="10" fill="{PNK}" opacity="0.5"/>'
         f'<path d="M{cx-14} {cy+20} Q{cx} {cy+34} {cx+14} {cy+20}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>')
    return grp(cx, cy, s, b)


def person(cx, cy, col, s=1.0):
    p = (f'<path d="M{cx-58} {cy+95} Q{cx-58} {cy-18} {cx} {cy-18} Q{cx+58} {cy-18} {cx+58} {cy+95} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-62}" r="42" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-14}" cy="{cy-66}" r="5" fill="{BLK}"/><circle cx="{cx+14}" cy="{cy-66}" r="5" fill="{BLK}"/>')
    return grp(cx, cy, s, p)


def mark(cx, cy, ok, r=40):
    if ok:
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="16"/>'
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>')


def d0(t, T):
    out = head(t, "産休で給料ゼロでも", 80, "約3分の2が出る", 104)
    p = prog(t, 0.4 * T, 1.0)
    out += grp(330, 770, pop(t, 0.2), ring(330, 770, 150, 2 / 3 * p))
    out += grp(330, 770, pop(t, 0.4 * T + 0.9), txt(330, 805, "2/3", 100, PNK))
    out += grp(770, 690, pop(t, 0.3), pill(770, 610, "給料", 50, 240) + txt(770, 780, "0円", 120, BLK))
    return out + grp(770, 920, pop(t, 0.4 * T + 0.9), pill(770, 930, "健康保険から", 42, 330, PNK))


def timeline(t, t0, late=0.0):
    c, u = 450, 7
    out = f'<line x1="110" y1="800" x2="970" y2="800" stroke="{BLK}" stroke-width="8" stroke-linecap="round" opacity="0.3"/>'
    wl, wr = 42 * u * prog(t, t0, 0.7), 56 * u * prog(t, t0 + 0.8, 0.7)
    out += hbar(c - wl, 760, wl, BLU, 80) + hbar(c + late, 760, wr, PNK, 80)
    out += hbar(c, 760, late, GLD, 80)
    out += grp(c - 147, 690, pop(t, t0 + 0.5), txt(c - 147, 720, "産前 42日", 54, BLU))
    out += grp(c + late + 196, 690, pop(t, t0 + 1.3), txt(c + late + 196, 720, "産後 56日", 54, PNK2))
    return out, c


def d1(t, T):
    out = head(t, "もらえる期間は", 80, "産前42日＋産後56日", 88)
    tl, c = timeline(t, 0.3)
    out += tl + baby(c, 800 - 8 * abs(math.sin(t * 5)), 0.9 * pop(t, 1.0))
    return out + grp(540, 940, pop(t, 0.6 * T), pill(540, 940, "会社を休んだ日が対象", 42, 520))


def d2(t, T):
    out = head(t, "1日あたりの金額は", 80, "給料平均÷30×2/3", 92)
    steps = [("12か月の給料の平均", BLK, 620), ("÷ 30日", BLU, 360), ("× 3分の2", PNK, 400)]
    for k, (lab, col, w) in enumerate(steps):
        t0 = 0.12 * T + k * 0.27 * T
        y = 600 + k * 150
        out += grp(540, y, pop(t, t0), pill(540, y, lab, 56, w, col))
        if k:
            out += grp(540, y - 75, pop(t, t0 - 0.1), txt(540, y - 58, "▼", 44, BLK))
    return out


def d3(t, T):
    out = head(t, "平均 月17万円なら", 80, "1日 3,780円", 120)
    p = prog(t, 0.3, 0.55 * T)
    out += grp(540, 680, pop(t, 0.2), txt(540, 770, f"{int(round(3780*p/10)*10):,}円", 170, PNK if p >= 1 else BLK))
    n = int(10 * clamp((t - 0.3) / (0.7 * T)))
    for k in range(n):
        out += coin(140 + k * 88, 900 - 6 * abs(math.sin(t * 6 + k)), 36)
    return out + grp(540, 560, pop(t, 0.3), pill(540, 568, "休んだ1日ごとに", 40, 400))


def d4(t, T):
    out = head(t, "ただし 対象は", 80, "加入している本人", 104)
    rows = [(BLU, "健康保険に入る本人", True), (GRN, "扶養に入っている家族", False)]
    for k, (col, lab, ok) in enumerate(rows):
        y = 545 + k * 180
        t0 = 0.1 * T + k * 0.25 * T
        out += grp(540, y + 80, pop(t, t0), card(110, y, 860, 160, person(200, y + 78, col, 0.62) + txt(290, y + 100, lab, 50, BLK, "start") + mark(900, y + 80, ok, 30)))
    return out + grp(540, 950, pop(t, 0.62 * T), pill(540, 950, "給料が出たら 差額だけ", 44, 600, PNK))


def d5(t, T):
    out = head(t, "予定日より遅れても", 80, "その分も出る", 120)
    late = 70 * prog(t, 0.3 * T, 0.8)
    tl, c = timeline(t, -5, late)
    out += tl + grp(c + 35, 610, pop(t, 0.3 * T + 0.6), pill(c + 35, 610, "遅れた日数", 34, 230, GLD, BLK))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["産休で給料が出ないあいだ、健康保険からお金が出ます。", "出産手当金です。"], cap="出産手当金のしくみ", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.4", "drop"), ("f0.4+0.9", "ding")]),
    dict(narr=["期間は、出産のまえ42日から、あと56日まで。"], cap="出産日は産前にふくむ", note="※ふたご以上は産前98日", draw=d1,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), (1.0, "pop"), (1.1, "swish"), ("f0.6", "pop")]),
    dict(narr=["1日あたり、12か月の給料の平均を30で割って、その3分の2。"], cap="1日ごとに計算する", note="※標準報酬月額の平均で計算", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.39", "pop"), ("f0.66", "pop")]),
    dict(narr=["平均が月17万円なら、1日3780円です。"], cap="月17万円なら1日3,780円", csize=58, note="※協会けんぽの計算例", draw=d3,
         sfx=[(0.0, "whoosh"), (0.3, "drop"), ("f0.55+0.3", "ding")]),
    dict(narr=["ただし、対象は健康保険に入っている本人だけ。", "給料が出たら、差額だけです。"], cap="扶養の家族は対象外", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.35", "pop"), ("f0.62", "pop")]),
    dict(narr=["予定日より遅れたにっすうぶんも、出ます。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), ("f0.3", "swish"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v062_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v062_shussanteate.mp4")
