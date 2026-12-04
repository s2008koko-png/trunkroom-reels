"""#069 標準報酬月額の決まり方（定時決定） — 4〜6月の給料の平均で、9月から翌年8月までの社会保険料が決まる。
Sources (fetched 2026-12-04):
日本年金機構 定時決定（算定基礎届） https://www.nenkin.go.jp/service/kounen/hokenryo/hoshu/20121017.html
日本年金機構 厚生年金保険の保険料 https://www.nenkin.go.jp/service/kounen/hokenryo/hoshu/20150515-01.html
日本年金機構 厚生年金保険料額表（令和8年度版） https://www.nenkin.go.jp/service/kounen/hokenryo/ryogaku/ryogakuhyo/20200825.files/R08ryougaku.pdf
日本年金機構 報酬比例部分 https://www.nenkin.go.jp/service/yougo/hagyo/hoshuhirei.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def month(cx, cy, lab, col=PNK, w=250, h=200):
    """A calendar leaf: coloured top strip with two rings, month name below."""
    g = card(cx - w / 2, cy - h / 2, w, h) + f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="56" rx="20" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    for dx in (-60, 60):
        g += f'<rect x="{cx+dx-9}" y="{cy-h/2-22}" width="18" height="50" rx="9" fill="{BLK}"/>'
    return g + txt(cx, cy + 70, lab, 96)


def stack(cx, base, n, col=GLD):
    """n coins seen from the side, piled up from `base`."""
    g = ""
    for k in range(n):
        y = base - k * 34
        g += f'<ellipse cx="{cx}" cy="{y}" rx="92" ry="26" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
    return g


def d0(t, T):
    out = head(t, "4〜6月に残業すると", 84, "保険料が1年上がる？", 92)
    for k, lab in enumerate(("4月", "5月", "6月")):
        cx = 230 + k * 310
        out += grp(cx, 670, pop(t, 0.15 + k * 0.2), month(cx, 670 - 8 * abs(math.sin(t * 5 + k)), lab))
    t0 = 0.5 * T
    p = prog(t, t0, 1.2)
    out += grp(540, 815, pop(t, t0 - 0.2, 0.25), f'<polygon points="500,790 580,790 540,838" fill="{BLK}"/>')
    bar = f'<rect x="110" y="850" width="860" height="130" rx="20" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    if p > 0:
        bar += f'<rect x="114" y="854" width="{852*p:.1f}" height="122" rx="16" fill="{PNK}"/>'
    for k in range(1, 12):
        bar += f'<line x1="{110+860/12*k:.1f}" y1="854" x2="{110+860/12*k:.1f}" y2="976" stroke="{BLK}" stroke-width="3" opacity="0.35"/>'
    out += grp(540, 915, pop(t, t0 - 0.3, 0.3), bar)
    return out + grp(540, 915, pop(t, t0 + 1.0, 0.3), txt(540, 940, "9月から翌年8月まで", 68, WHT))


def d1(t, T):
    out = head(t, "3か月の平均で", 84, "ランクが決まる", 110)
    base, vals = 960, ((250, "4月", 28), (470, "5月", 32), (690, "6月", 30))
    out += f'<line x1="200" y1="{base+4}" x2="880" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for k, (x, lab, v) in enumerate(vals):
        t0 = 0.2 + k * 0.3
        h = (v - 18) * 22 * prog(t, t0, 0.45)
        if h > 0:
            out += f'<rect x="{x}" y="{base-h:.1f}" width="140" height="{h:.1f}" rx="8" fill="{BLK}"/>'
            out += grp(x + 70, base - 40, pop(t, t0 + 0.2, 0.25), txt(x + 70, base - 24, lab, 50, WHT))
            out += grp(x + 70, base - h + 94, pop(t, t0 + 0.3, 0.25), txt(x + 70, base - h + 110, f"{v}万", 46, YEL))
    ta = 0.5 * T
    a = prog(t, ta, 0.6)
    ya = base - (30 - 18) * 22
    if a > 0:
        out += f'<line x1="200" y1="{ya}" x2="{200+680*a:.1f}" y2="{ya}" stroke="{PNK}" stroke-width="12" stroke-dasharray="30 16" stroke-linecap="round"/>'
    out += grp(820, 600, pop(t, ta + 0.5), pill(820, 600, "平均30万円", 46, 320, PNK))
    return out


def d2(t, T):
    out = head(t, "残業代も通勤手当も", 84, "ぜんぶ ふくむ", 110)
    out += grp(540, 775, pop(t, 0.1), f'<rect x="250" y="560" width="580" height="430" rx="24" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-dasharray="26 14"/>')
    rows = (("基本給", BLK, WHT, 912, 0.2), ("通勤手当", BLU, WHT, 790, 0.3 * T), ("残業代", PNK, WHT, 668, 0.55 * T))
    for lab, col, fg, y, t0 in rows:
        p = prog(t, t0, 0.5)
        if p <= 0:
            continue
        x = 1300 - 760 * p
        wob = 4 * math.sin(t * 6 + y) if lab == "残業代" else 0
        out += grp(x, y, 1 + 0.04 * (lab == "残業代") * math.sin(t * 9), pill(x, y, lab, 58, 500, col, fg), rot=wob)
    return out


def d3(t, T):
    out = head(t, "平均30万→32万円で", 80, "月1,830円ふえる", 104)
    rows = (("平均30万円のとき", 27450, BLK, "27,450円", 0.15), ("平均32万円のとき", 29280, PNK, "29,280円", 0.3 * T))
    for k, (lab, v, col, val, t0) in enumerate(rows):
        y = 550 + k * 150
        w = v / 29280 * 560
        out += grp(300, y + 20, pop(t, t0, 0.3), txt(120, y + 38, lab, 44, BLK, "start"))
        out += hbar(120, y + 54, w * prog(t, t0 + 0.15, 0.6), col)
        out += grp(120 + w + 130, y + 86, pop(t, t0 + 0.6, 0.3), txt(120 + w + 22, y + 104, val, 54, col, "start"))
    t2 = 0.62 * T
    out += grp(540, 900, pop(t, t2) * (1 + 0.03 * math.sin(t * 9)), txt(540, 950, "＋1,830円／月", 120, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし損とは限らない", 84, "将来の年金もふえる", 96)
    t1, t2 = 0.25 * T, 0.6 * T
    out += grp(290, 900, pop(t, 0.15), stack(290, 900, 3))
    a = prog(t, t1, 0.45)
    if a > 0:
        out += stack(290, 900 - 3 * 34 - 220 * (1 - a), 1, PNK)
    out += grp(290, 965, pop(t, 0.25), pill(290, 965, "保険料", 44, 260))
    out += grp(790, 900, pop(t, 0.3), stack(790, 900, 3))
    b = prog(t, t2, 0.45)
    if b > 0:
        out += stack(790, 900 - 3 * 34 - 220 * (1 - b), 1, PNK)
    out += grp(790, 965, pop(t, 0.4), pill(790, 965, "将来の年金", 44, 300))
    ax = 12 * math.sin(t * 6)
    out += grp(540, 800, pop(t, 0.45 * T, 0.3), f'<polygon points="{470+ax},775 {560+ax},775 {560+ax},745 {620+ax},800 {560+ax},855 {560+ax},825 {470+ax},825" fill="{BLK}"/>')
    return out + grp(790, 600, pop(t, t2 + 0.3), icon("old", 725, 540))


def d5(t, T):
    out = head(t, "給与明細の保険料を", 84, "見てみよう", 124)
    doc = card(380, 550, 320, 290) + f'<rect x="380" y="550" width="320" height="64" rx="20" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(540, 598, "給与明細", 44, WHT)
    for k in range(4):
        col = PNK if k == 2 else BLK
        doc += f'<line x1="412" y1="{656+k*46}" x2="560" y2="{656+k*46}" stroke="{col}" stroke-width="9" stroke-linecap="round"/>'
        doc += f'<line x1="600" y1="{656+k*46}" x2="668" y2="{656+k*46}" stroke="{col}" stroke-width="9" stroke-linecap="round"/>'
    out += grp(540, 695, pop(t, 0.2), doc)
    mx, my = 560 + 90 * math.sin(t * 2.2), 730 + 40 * math.sin(t * 3.1)
    lens = (f'<line x1="{mx+48:.1f}" y1="{my+48:.1f}" x2="{mx+112:.1f}" y2="{my+112:.1f}" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>'
            f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="64" fill="{WHT}" fill-opacity="0.45" stroke="{BLK}" stroke-width="12"/>')
    out += grp(mx, my, pop(t, 0.4), lens)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["4月から6月に残業が多いと、社会保険料が1年間、上がることがあります。"], cap="春の給料が1年ひびく", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.35, "pop"), (0.55, "pop"), ("f0.5", "swish"), ("f0.5+1.0", "ding")]),
    dict(narr=["3か月の給料の平均で、ランクが決まります。", "標準報酬月額といいます。"], cap="標準報酬月額という", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), (0.5, "tick"), (0.8, "tick"), ("f0.5", "swish"), ("f0.5+0.5", "pop")]),
    dict(narr=["残業代や通勤手当も、ふくめて計算します。"], cap="税引き前の給料で計算", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "pop"), ("f0.55", "ding")]),
    dict(narr=["平均が30万から32万円に上がると、厚生年金の保険料は月1,830円ふえます。"], cap="9月から翌年8月まで",
         note="※厚生年金保険料の本人負担分（令和8年度）", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "tick"), ("f0.3", "tick"), ("f0.62", "ding")]),
    dict(narr=["ただし、損とは限りません。", "将来の厚生年金も、ふえます。"], cap="年金は報酬をもとに計算", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.25", "pop"), ("f0.6", "pop"), ("f0.6+0.3", "ding")]),
    dict(narr=["給与明細の保険料を、見てみよう。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v069_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v069_santei.mp4")
