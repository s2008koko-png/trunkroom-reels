"""#056 子ども・子育て支援金 — 令和8年4月分から、医療保険料とあわせて拠出（被用者保険は5月給与から天引き開始）。
被用者保険（協会けんぽ・健保組合・共済組合）の令和8年度の支援金率は一律0.23%。
月額＝標準報酬月額×0.0023（賞与も標準賞与額×0.0023）。被保険者と事業主で折半（国保・後期は被保険者のみ）。
計算例：標準報酬月額30万円 → 690円 → 本人345円（率からの計算）。
使い道（法律で子育て支援関係に限定）：児童手当の拡充／妊婦のための支援給付（10万円）／こども誰でも通園制度／
出生後休業支援給付／育児時短就業給付／国民年金第1号被保険者の育児期間の保険料免除 等。
全ての世代・企業が拠出（子どものいない人・高齢者も）。支援金総額の目安：令和8年度 概ね6,000億円／9年度 概ね8,000億円／10年度 概ね1兆円。
Sources (fetched 2026-11-29): 協会けんぽ 子ども・子育て支援金率 https://www.kyoukaikenpo.or.jp/about/business/insurance_rate/003/index.html /
こども家庭庁「子ども・子育て支援金制度について」令和8年3月 https://www.mhlw.go.jp/content/12401000/001670257.pdf /
子ども・子育て支援金に関するQ&A（厚生労働省・こども家庭庁 令和8年2月12日） https://www.mhlw.go.jp/hourei/doc/tsuchi/T260216S0101.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

NOTE = "※標準報酬月額30万円の計算例・令和8年度"


def heart(cx, cy, r=60, col=PNK, s=1.0):
    """Original heart shape, about 2r wide."""
    h = (f'<path d="M{cx} {cy+r*0.95:.1f} C{cx-r*1.6:.1f} {cy-r*0.1:.1f} {cx-r*0.9:.1f} {cy-r*1.2:.1f} {cx} {cy-r*0.4:.1f} '
         f'C{cx+r*0.9:.1f} {cy-r*1.2:.1f} {cx+r*1.6:.1f} {cy-r*0.1:.1f} {cx} {cy+r*0.95:.1f} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    return grp(cx, cy, s, h)


def d0(t, T):
    out = head(t, "2026年4月分から", 90, "天引きが1つ増えた", 100)
    out += card(150, 540, 780, 450, txt(540, 606, "給料から引かれるもの", 46, BLK)
                + f'<line x1="180" y1="628" x2="900" y2="628" stroke="{BLK}" stroke-width="5"/>')
    for k, (lab, col) in enumerate((("健康保険料", GRN), ("厚生年金保険料", GRN), ("雇用保険料", GRN))):
        y = 690 + k * 72
        out += grp(540, y, pop(t, 0.1 + k * 0.1, 0.3), f'<circle cx="215" cy="{y-16}" r="16" fill="{col}" stroke="{BLK}" stroke-width="5"/>' + txt(250, y, lab, 46, BLK, "start"))
    t0 = 0.5 * T
    y = 918
    row = (f'<rect x="174" y="{y-58}" width="732" height="92" rx="14" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
           + txt(204, y + 6, "子ども・子育て支援金", 50, WHT, "start") + txt(884, y + 4, "NEW", 40, YEL, "end"))
    sh = 8 * math.sin(t * 40) * (1 - clamp((t - t0 - 0.35) / 0.5)) if t > t0 + 0.35 else 0
    return out + grp(540 + sh, y - 12, pop(t, t0), row)


def d1(t, T):
    out = head(t, "名前は", 76, "子ども・子育て支援金", 88)
    p = prog(t, 0.4 * T, 0.9)
    xa, xb = 250 + 170 * p, 830 - 170 * p
    out += grp(xa, 690, pop(t, 0.15), coin(xa, 690, 80, GRN, WHT))
    out += grp(xb, 690, pop(t, 0.3), coin(xb, 690, 80, PNK, WHT))
    out += grp(xa, 815, pop(t, 0.25), txt(xa - 20 * p, 830, "健康保険料", 44, BLK))
    out += grp(xb, 815, pop(t, 0.4), txt(xb + 20 * p, 830, "支援金", 44, PNK))
    if p > 0.95:
        out += grp(540, 690, pop(t, 0.4 * T + 0.85), txt(540, 722, "＋", 90, BLK))
    out += grp(540, 935, pop(t, 0.4 * T + 0.9), pill(540, 935, "いっしょに集める", 54, 560))
    return out


def d2(t, T):
    out = head(t, "月給30万円なら", 100, "本人は月345円", 110)
    out += grp(540, 595, pop(t, 0.15), txt(540, 618, "30万円 × 0.23% ＝ 690円", 62, BLK))
    t0 = 0.45 * T
    g = 40 * prog(t, t0, 0.6)
    out += grp(335, 745, pop(t, 0.3), f'<rect x="{130-g/2:.1f}" y="670" width="410" height="150" rx="12" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(335 - g / 2, 768, "会社", 66, WHT))
    out += grp(745, 745, pop(t, 0.3), f'<rect x="{540+g/2:.1f}" y="670" width="410" height="150" rx="12" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(745 + g / 2, 768, "本人", 66, WHT))
    out += grp(335, 880, pop(t, t0 + 0.3), txt(335 - g / 2, 900, "345円", 70, BLU))
    out += grp(745, 880, pop(t, t0 + 0.45), txt(745 + g / 2, 906, "345円", 86, PNK))
    out += grp(540, 965, pop(t, 0.75 * T), txt(540, 985, "半分ずつ", 46, BLK))
    return out


def d3(t, T):
    out = head(t, "使い道は", 100, "子育て支援だけ", 120)
    items = [("児童手当", PNK, 100, 545), ("妊婦への給付", BLU, 560, 545), ("育休の給付", GRN, 100, 775), ("だれでも通園", GLD, 560, 775)]
    for k, (lab, col, x, y) in enumerate(items):
        inner = heart(x + 75, y + 100, 38, col) + txt(x + 265, y + 122, lab, 46 if len(lab) > 5 else 54, BLK)
        out += grp(x + 210, y + 102, pop(t, 0.3 * T + k * 0.3), card(x, y, 420, 205, inner))
    return out


def d4(t, T):
    out = head(t, "子どもがいない人も", 90, "全世代で払う", 120)
    base = 960
    bars = [("2026年度", 6, "6,000億円"), ("2027年度", 8, "8,000億円"), ("2028年度", 10, "1兆円")]
    out += f'<line x1="130" y1="{base+4}" x2="950" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for k, (yr, v, lab) in enumerate(bars):
        x, t0 = 160 + k * 270, (0.4 + k * 0.14) * T
        h = v * 31 * prog(t, t0, 0.5)
        col = PNK if k == 2 else BLK
        if h > 2:
            out += f'<rect x="{x}" y="{base-h:.1f}" width="220" height="{h:.1f}" rx="8" fill="{col}"/>'
        out += grp(x + 110, base - 40, pop(t, t0 + 0.2, 0.3), txt(x + 110, base - 26, yr, 40, WHT))
        out += grp(x + 110, base - v * 31 - 40, pop(t, t0 + 0.35, 0.3), txt(x + 110, base - v * 31 - 20, lab, 48, col))
    out += grp(300, 590, pop(t, 0.15), pill(300, 590, "支援金の総額", 44, 340))
    return out


def d5(t, T):
    out = head(t, "新しい天引きは", 100, "子育て支援に使う", 110)
    for k, cx in enumerate((250, 540, 830)):
        cy = 690 - 34 * abs(math.sin(t * 6 + k * 0.9))
        out += heart(cx, cy, 80, (PNK, BLU, GRN)[k], pop(t, 0.2 + k * 0.15))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["2026年4月分から、給料の天引きが1つ増えました。"], cap="4月分から新しい天引き", note="※会社員などは5月の給与から天引き開始", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.5", "pop"), ("f0.5+0.35", "ding")]),
    dict(narr=["名前は、子ども子育て支援金。", "健康保険料といっしょに集めます。"], cap="健康保険料といっしょ", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.4", "swish"), ("f0.4+0.9", "ding")]),
    dict(narr=["会社員は、月給のめやすの0.23パーセント。", "会社と半分ずつで、月給30万円なら月345円。"], cap="会社と半分ずつ払う", note=NOTE, draw=d2,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.45", "swish"), ("f0.45+0.45", "ding")]),
    dict(narr=["使い道は、法律で子育て支援だけ。", "児童手当や、育休の給付など。"], cap="使い道は法律で限定", draw=d3,
         sfx=[(0.0, "whoosh")] + [(f"f0.3+{k*0.3:.2f}", "pop") for k in range(4)]),
    dict(narr=["子どもがいない人も払います。", "総額は、2028年度まで増える予定。"], cap="総額は段階的に増える",
         note="※支援金総額の目安（こども家庭庁資料）", draw=d4, sfx=[(0.0, "whoosh"), ("f0.4", "tick"), ("f0.54", "tick"), ("f0.68", "tick"), ("f0.68+0.4", "ding")]),
    dict(narr=["支援金は、子育て支援に使うお金。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v056_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v056_shienkin.mp4")
