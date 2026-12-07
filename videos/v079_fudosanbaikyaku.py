"""#079 家や土地を売ったときの税金 — 譲渡価額−（取得費＋譲渡費用）＝もうけに課税・給与などと分けて計算（分離課税）・売った年の1月1日現在で所有5年以下＝短期（所得税30%＋住民税9%）／5年超＝長期（所得税15%＋住民税5%）・ほかに復興特別所得税（所得税額の2.1%）・マイホームは最高3,000万円の特別控除（条件あり・確定申告が必要）。
Sources (fetched 2026-12-07):
国税庁 暮らしの税情報（令和8年度版）土地や建物を売ったとき（計算式・長期／短期の区分・税率・分離課税・3,000万円の特別控除）
  https://www.nta.go.jp/publication/pamph/koho/kurashi/html/05_3.htm
国税庁 No.3208 長期譲渡所得の税額の計算（令和8年4月1日現在法令等・1月1日現在の所有期間5年超・15%〈住民税5%〉・復興特別所得税2.1%）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/joto/3208.htm
国税庁 No.3302 マイホームを売ったときの特例（令和8年4月1日現在法令等・所有期間の長短に関係なく最高3,000万円・適用要件・確定申告が必要）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/joto/3302.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"
NOTE = "※所得税＋住民税。ほかに復興特別所得税"


def bighouse(cx, cy, s=1.0, roof=BLU):
    """Original house ~260px wide at s=1 with a 'for sale' feel (door + window)."""
    g = (f'<rect x="{cx-100}" y="{cy-20}" width="200" height="150" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<polygon points="{cx-135},{cy-14} {cx},{cy-125} {cx+135},{cy-14}" fill="{roof}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-70}" y="{cy+40}" width="52" height="90" fill="{BLK}"/>'
         f'<rect x="{cx+15}" y="{cy+25}" width="62" height="56" fill="{YEL}" stroke="{BLK}" stroke-width="6"/>'
         f'<line x1="{cx+46}" y1="{cy+25}" x2="{cx+46}" y2="{cy+81}" stroke="{BLK}" stroke-width="5"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "家や土地を売ったもうけ", 80, "税金は39%か20%", 100)
    out += bighouse(255, 760 - 8 * abs(math.sin(t * 5)), pop(t, 0.2))
    out += grp(255, 940, pop(t, 0.4), pill(255, 940, "売る", 46, 200, PNK))
    hi = int(t / 0.7) % 2
    for k, (lab, y) in enumerate((("約39%", 575), ("約20%", 790))):
        on = hi == k and t > 0.9
        c = (f'<rect x="500" y="{y}" width="460" height="180" rx="20" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="8"/>'
             + txt(730, y + 130, lab, 120, WHT if on else BLK))
        out += grp(730, y + 90, pop(t, 0.35 + k * 0.3) * (1.05 if on else 1.0), c)
    return out


def d1(t, T):
    out = head(t, "税金がかかるのは", 84, "もうけだけ", 130)
    rows = [("売った値段", 0, 760, GLD, 0.08 * T), ("買った値段＋手数料など", 0, 520, GRY, 0.3 * T), ("もうけ", 520, 240, PNK, 0.62 * T)]
    for k, (lab, dx, w, col, t0) in enumerate(rows):
        y = 550 + k * 140
        out += grp(130 + dx + 150, y + 20, pop(t, t0, 0.3), txt(130 + dx, y + 36, lab, 44, PNK if k == 2 else BLK, "start"))
        out += hbar(130 + dx, y + 52, w * prog(t, t0 + 0.15, 0.6), col)
    if t > 0.62 * T:
        out += f'<line x1="650" y1="560" x2="650" y2="950" stroke="{BLK}" stroke-width="5" stroke-dasharray="12 10"/>'
    out += monster(330, 890 - 8 * abs(math.sin(t * 5)), RED, t, 0.5 * pop(t, 0.62 * T + 0.4))
    return out


def d2(t, T):
    out = head(t, "持っていたのが", 84, "5年こえるとほぼ半分", 86)
    u, base = 8.4, 925
    cols = [(170, "5年以下", [(30, RED, "所得税30%"), (9, BLU, "住民税9%")], "約39%", 0.1 * T), (610, "5年超", [(15, RED, "所得税15%"), (5, BLU, "住民税5%")], "約20%", 0.5 * T)]
    out += f'<line x1="130" y1="{base+4}" x2="950" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for x, lab, segs, tot, t0 in cols:
        out += grp(x + 150, base + 50, pop(t, t0, 0.3), txt(x + 150, base + 62, lab, 48))
        h0 = 0
        for j, (v, col, name) in enumerate(segs):
            p = prog(t, t0 + 0.15 + j * 0.45, 0.4)
            h = v * u * p
            if h > 1:
                out += f'<rect x="{x}" y="{base-h0-h:.1f}" width="300" height="{h:.1f}" fill="{col}" stroke="{BLK}" stroke-width="6"/>'
            if p > 0.95:
                out += txt(x + 150, base - h0 - v * u / 2 + 12, name, 34 if v > 5 else 30, WHT)
            h0 += v * u
        out += grp(x + 150, base - h0 - 40, pop(t, t0 + 1.1, 0.3), txt(x + 150, base - h0 - 18, tot, 60, PNK if x > 400 else BLK))
    return out


def d3(t, T):
    out = head(t, "5年を数えるのは", 84, "売った年の1月1日", 96)
    xa, xj, xs, y = 150, 720, 910, 760
    p = clamp((t - 0.15 * T) / (0.55 * T))
    x = xa + (xs - xa) * p
    out += f'<line x1="{xa}" y1="{y}" x2="{xs}" y2="{y}" stroke="{WHT}" stroke-width="34" stroke-linecap="round"/>'
    out += f'<line x1="{xa}" y1="{y}" x2="{xs}" y2="{y}" stroke="{BLK}" stroke-width="8" stroke-linecap="round" opacity="0.25"/>'
    out += f'<line x1="{xa}" y1="{y}" x2="{min(x, xj):.1f}" y2="{y}" stroke="{PNK}" stroke-width="26" stroke-linecap="round"/>'
    if x > xj:
        out += f'<line x1="{xj}" y1="{y}" x2="{x:.1f}" y2="{y}" stroke="{GRY}" stroke-width="26"/>'
    out += txt(xa, y + 80, "買った日", 40) + f'<circle cx="{xa}" cy="{y}" r="20" fill="{BLK}"/>'
    flag = (f'<line x1="{xj}" y1="{y+30}" x2="{xj}" y2="{y-150}" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/>'
            f'<polygon points="{xj},{y-150} {xj-170},{y-150} {xj-170},{y-80} {xj},{y-80}" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>' + txt(xj - 85, y - 100, "1月1日", 40, WHT))
    out += grp(xj, y, pop(t, 0.15 * T + 0.2), flag)
    out += grp(xs, y + 60, pop(t, 0.15 * T + 0.55 * T - 0.2, 0.3), txt(xs, y + 80, "売った日", 40))
    out += f'<circle cx="{x:.1f}" cy="{y}" r="26" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>'
    out += grp(330, 640, pop(t, 0.3 * T), pill(330, 640, "ここまでを数える", 40, 400, PNK))
    out += grp(815, 930, pop(t, 0.72 * T), pill(815, 930, "数えない", 38, 220, BLK))
    return out


def d4(t, T):
    out = head(t, "ただし住んでいた家は", 84, "最高3,000万円引ける", 88)
    out += bighouse(230, 720, 0.85 * pop(t, 0.15), roof=GRN)
    p = prog(t, 0.45 * T, 0.9)
    out += grp(700, 590, pop(t, 0.25, 0.3), txt(440, 606, "もうけ 2,000万円", 48, BLK, "start"))
    w = 480 * (1 - p)
    out += f'<rect x="440" y="625" width="480" height="80" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    if w > 6:
        out += f'<rect x="444" y="629" width="{w-8:.1f}" height="72" rx="6" fill="{PNK}"/>'
    sh = (f'<path d="M680 740 L800 770 L800 850 Q800 915 680 950 Q560 915 560 850 L560 770 Z" fill="{GRN}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
          + txt(680, 838, "−3,000", 50, WHT) + txt(680, 892, "万円", 44, WHT))
    out += grp(680, 845, pop(t, 0.3 * T) * (1 + 0.05 * math.sin(t * 8)), sh)
    out += grp(880, 850, pop(t, 0.45 * T + 0.9), txt(880, 840, "課税", 44) + txt(880, 915, "0円", 76, PNK))
    return out


def d5(t, T):
    out = head(t, "売る前に", 90, "持った年数をチェック", 86)
    out += bighouse(400, 720 - 8 * abs(math.sin(t * 5)), 0.8 * pop(t, 0.2))
    bub = (f'<path d="M560 560 H800 Q830 560 830 590 V720 Q830 750 800 750 H640 L590 800 L600 750 H560 Q530 750 530 720 V590 Q530 560 560 560 Z" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
           + txt(680, 700, "何年？", 84, PNK))
    out += grp(680, 660, pop(t, 0.4) * (1 + 0.05 * math.sin(t * 7)), bub)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["家や土地を売ったもうけ。", "税金は、約39パーセントか、約20パーセント。"], cap="持っていた年数で変わる", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.65, "pop"), ("f0.6", "tick"), ("f0.85", "tick")]),
    dict(narr=["税金がかかるのは、もうけだけ。", "売った値段から、買った値段などを引きます。"], cap="かかるのはもうけだけ", note="※給与などとは分けて計算（分離課税）", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.3", "tick"), ("f0.62", "ding"), ("f0.62+0.4", "chomp")]),
    dict(narr=["5年以下なら、所得税と住民税で約39パーセント。", "5年をこえると、約20パーセント。"], cap="5年をこえるとほぼ半分", note="※ほかに復興特別所得税（所得税の2.1%）", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1+0.15", "tick"), ("f0.1+0.6", "tick"), ("f0.5+0.15", "tick"), ("f0.5+0.6", "tick"), ("f0.5+1.1", "ding")]),
    dict(narr=["5年は、売った年の1月1日で数えます。"], cap="数えるのは売った年の1月1日", csize=56, draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.15", "swish"), ("f0.15+0.2", "pop"), ("f0.72", "pop")]),
    dict(narr=["ただし、住んでいた家なら、最高3,000万円を引けます。", "条件と確定申告が必要です。"], cap="マイホームは3,000万円控除", csize=56, note="※もうけ2,000万円の例。条件あり・要確定申告", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "pop"), ("f0.45", "swish"), ("f0.45+0.9", "ding")]),
    dict(narr=["売る前に、持った年数をたしかめよう。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v079_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v079_fudosanbaikyaku.mp4")
