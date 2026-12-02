"""#063 障害者控除 — 本人や家族に障害があると所得から27万円（特別障害者40万円・同居特別障害者75万円）.
Sources (fetched 2026-12-02):
  国税庁 No.1160 障害者控除（令和8年4月1日現在法令等） https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1160.htm
  国税庁 令和8年分 各種控除について（給与所得者用） https://www.nta.go.jp/publication/pamph/gensen/nencho2026/pdf/302.pdf
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def person(cx, cy, col, s=1.0):
    p = (f'<path d="M{cx-58} {cy+95} Q{cx-58} {cy-18} {cx} {cy-18} Q{cx+58} {cy-18} {cx+58} {cy+95} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-62}" r="42" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-14}" cy="{cy-66}" r="5" fill="{BLK}"/><circle cx="{cx+14}" cy="{cy-66}" r="5" fill="{BLK}"/>')
    return grp(cx, cy, s, p)


def techo(cx, cy, col, l1, l2):
    """A small notebook (手帳) 260x290 with a white label."""
    return (f'<rect x="{cx-130}" y="{cy-145}" width="260" height="290" rx="22" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{cx-130}" y="{cy-145}" width="40" height="290" rx="14" fill="{BLK}" opacity="0.35"/>'
            f'<rect x="{cx-76}" y="{cy-70}" width="196" height="130" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
            + txt(cx + 22, cy - 12, l1, 30) + txt(cx + 22, cy + 32, l2, 30))


def d0(t, T):
    out = head(t, "障害のある人・家族は", 80, "27万円 引ける", 112)
    p = prog(t, 0.4 * T, 0.8)
    out += card(120, 580, 840, 130, f'<rect x="124" y="584" width="{832-200*p:.1f}" height="122" rx="16" fill="{GLD}"/>' + txt(160, 668, "所得", 64, BLK, "start"))
    by = 584 + 230 * p
    out += (f'<rect x="756" y="{by:.1f}" width="200" height="122" rx="16" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(856, by + 82, "27万円", 56, WHT))
    return out + grp(400, 880, pop(t, 0.4 * T + 0.8), pill(400, 880, "ここは税金の計算から外す", 40, 560))


def d1(t, T):
    out = head(t, "障害の重さで", 80, "金額は3つ", 124)
    out += f'<line x1="130" y1="984" x2="950" y2="984" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for k, (v, col, lab) in enumerate(((27, BLU, "障害者"), (40, GRN, "特別"), (75, PNK, "同居特別"))):
        t0 = 0.08 * T + k * 0.3 * T
        x, h = 170 + k * 270, v * 4.5 * prog(t, t0, 0.6)
        if h > 0:
            out += f'<rect x="{x}" y="{980-h:.1f}" width="200" height="{h:.1f}" rx="10" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
        out += grp(x + 100, 950, pop(t, t0 + 0.4, 0.3), txt(x + 100, 962, lab, 40, WHT))
        out += grp(x + 100, 960 - v * 4.5, pop(t, t0 + 0.5, 0.3), txt(x + 100, 962 - v * 4.5, f"{v}万円", 64, BLK))
    return out


def d2(t, T):
    out = head(t, "対象になるのは", 80, "本人と家族", 124)
    for k, (col, lab) in enumerate(((BLU, "本人"), (PNK, "配偶者"), (GRN, "扶養親族"))):
        x, t0 = 100 + k * 305, 0.1 * T + k * 0.18 * T
        out += grp(x + 135, 720, pop(t, t0), card(x, 555, 270, 330, person(x + 135, 700 - 8 * abs(math.sin(t * 5 + k)), col, 0.95) + txt(x + 135, 860, lab, 50)))
    return out + grp(540, 950, pop(t, 0.62 * T), pill(540, 950, "16歳未満の子も対象", 44, 520, PNK))


def d3(t, T):
    out = head(t, "たとえば", 80, "手帳を持っている人", 96)
    items = [(230, BLU, "身体障害者", "手帳"), (540, PNK, "精神障害者", "保健福祉手帳"), (850, GRN, "知的障害", "の判定")]
    for k, (cx, col, l1, l2) in enumerate(items):
        t0 = 0.08 * T + k * 0.28 * T
        out += grp(cx, 760, pop(t, t0), techo(cx, 760, col, l1, l2), rot=4 * math.sin(t * 3 + k))
    return out


def d4(t, T):
    out = head(t, "ただし 27万円が", 80, "もどるわけではない", 96)
    out += grp(540, 610, pop(t, 0.2), card(190, 545, 700, 130, txt(230, 632, "所得から引く", 44, BLK, "start") + txt(850, 640, "27万円", 76, BLK, "end")))
    out += grp(540, 742, pop(t, 0.45 * T), pill(540, 742, "× 税率10%", 50, 380, BLU))
    p = prog(t, 0.55 * T, 0.8)
    val = int(round(27000 * p / 1000) * 1000)
    out += grp(540, 895, pop(t, 0.55 * T), card(190, 810, 700, 170, txt(230, 918, "へる所得税", 44, BLK, "start") + txt(850, 926, f"{val:,}円", 84, PNK, "end")))
    return out


def d5(t, T):
    out = head(t, "会社員は", 80, "年末調整で書くだけ", 96)
    out += grp(540, 695, pop(t, 0.2), card(390, 545, 300, 300))
    for k in range(4):
        w = 220 * prog(t, 0.4 + k * 0.3, 0.3)
        if w > 0:
            out += f'<rect x="430" y="{590+k*58}" width="{w:.1f}" height="20" rx="10" fill="{BLK}" opacity="0.6"/>'
    out += grp(650, 800, pop(t, 0.4 + 4 * 0.3), f'<circle cx="650" cy="800" r="46" fill="{GRN}" stroke="{BLK}" stroke-width="8"/><path d="M628 800 L645 818 L674 784" fill="none" stroke="{WHT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    out += person(200, 720 - 14 * abs(math.sin(t * 5)), BLU, 0.9 * pop(t, 0.3)) + person(880, 720 - 14 * abs(math.sin(t * 5 + 1)), PNK, 0.9 * pop(t, 0.45))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["本人や家族に障害があると、所得から27万円引けます。"], cap="障害者控除のしくみ", note="※国税庁 No.1160 障害者控除", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.4", "drop"), ("f0.4+0.8", "ding")]),
    dict(narr=["重い障害なら40万円。", "同居の家族なら75万円です。"], cap="27万・40万・75万円", note="※特別障害者40万円／同居特別障害者75万円", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.38", "tick"), ("f0.68", "tick"), ("f0.68+0.5", "ding")]),
    dict(narr=["対象は、本人、配偶者、扶養親族。", "16歳未満の子どもも対象です。"], cap="家族の分も引ける", note="※配偶者・親族は所得などの条件あり", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.28", "pop"), ("f0.46", "pop"), ("f0.62", "ding")]),
    dict(narr=["身体障害者手帳や、精神障害者保健福祉手帳を持つ人などです。"], cap="手帳などで決まる", note="※身体1・2級／精神1級は特別障害者", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.08", "pop"), ("f0.36", "pop"), ("f0.64", "pop")]),
    dict(narr=["ただし、27万円がもどるわけではありません。", "税率10パーセントなら、2万7千円へります。"], cap="税率10%なら2.7万円", note="※所得税率10%の人の計算例", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "pop"), ("f0.55", "drop"), ("f0.55+0.8", "ding")]),
    dict(narr=["会社員は、年末調整で書いて出します。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", note="※扶養控除等申告書に書く", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (1.6, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v063_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v063_shogaisha.mp4")
