"""#137 昇給すると社会保険料は4か月目から変わる（標準報酬月額の随時改定・月額変更届）
定時決定：毎年1回。7月1日現在の被保険者について4・5・6月の報酬で決め直し、9月から翌年8月まで適用。
随時改定：昇給・降給などで報酬が大幅に変わったとき、定時決定を待たずに改定。3つの条件をすべて満たす場合：
 (1) 昇給・降給などで固定的賃金に変動があった（基本給・日給や時給の単価・住宅手当など固定的な手当の追加や増減 など）
 (2) 変動月からの3か月間の報酬の平均による標準報酬月額と、これまでの標準報酬月額に2等級以上の差が生じた
 (3) 3か月とも支払基礎日数が17日以上（特定適用事業所の短時間労働者は11日以上）
変更後の報酬を初めて受けた月から起算して4か月目の標準報酬月額から改定。
残業手当などの非固定的賃金の増減だけで2等級以上の差が出ても、随時改定の対象外。
Sources (fetched 2026-12-26 JST):
日本年金機構 随時改定（月額変更届） https://www.nenkin.go.jp/service/kounen/hokenryo/hoshu/20150515-02.html
日本年金機構 定時決定（算定基礎届） https://www.nenkin.go.jp/service/kounen/hokenryo/hoshu/20121017.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"


def maru(cx, cy, r=46, sw=16):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="{sw}"/>'


def batsu(cx, cy, r=42, sw=18):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round"/>')


def arrow(cx, cy, col, up=True, s=1.0):
    d = -1 if up else 1
    g = (f'<polygon points="{cx-44},{cy} {cx+44},{cy} {cx},{cy+d*54}" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="{cx-18}" y="{cy if up else cy-46}" width="36" height="46" fill="{col}" stroke="{BLK}" stroke-width="7"/>')
    return grp(cx, cy, s, g)


def mcal(cx, cy, label, col, s=1.0):
    g = (f'<rect x="{cx-92}" y="{cy-100}" width="184" height="200" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-92} {cy-40} L{cx-92} {cy-84} Q{cx-92} {cy-100} {cx-76} {cy-100} L{cx+76} {cy-100} Q{cx+92} {cy-100} {cx+92} {cy-84} L{cx+92} {cy-40} Z" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
         + txt(cx, cy + 68, label, 76, BLK))
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "給料が大きく上がると", 80, "4か月目から保険料も", 92)
    t2 = 0.5 * T
    for k in range(4):
        x = 105 + k * 220
        tk = 0.1 * T + k * 0.12 * T if k < 3 else t2
        last = k == 3
        on = t > tk
        inner = txt(x + 95, 618, f"{k+1}か月目", 36, WHT if (last and on) else BLK)
        fill = PNK if (last and on) else WHT
        box = f'<rect x="{x}" y="570" width="190" height="240" rx="20" fill="{fill}" stroke="{BLK}" stroke-width="8"/>' + inner
        if on:
            dy = 8 * math.sin(t * 6 + k)
            box += arrow(x + 95, 700 + dy, GLD if not last else GRN)
            box += txt(x + 95, 790, "保険料" if last else "給料", 40, WHT if last else BLK)
        out += grp(x + 95, 690, 1 + 0.12 * max(0, 1 - abs(t - tk - 0.06) / 0.1), box)
    p = prog(t, t2 - 0.5, 0.6)
    out += monster(210 + 640 * p, 910 - 40 * math.sin(p * math.pi), GRN, t, 0.5 * pop(t, 0.3), chomp=t > t2)
    return out


def d1(t, T):
    out = head(t, "社会保険料の見直しは", 80, "ふつう年に1回", 110)
    months = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7, 8]
    t2 = 0.55 * T
    for k, m in enumerate(months):
        x = 124 + k * 70
        ch = k >= 6 and t > t2 + (k - 6) * 0.1
        g = f'<rect x="{x}" y="590" width="62" height="100" rx="10" fill="{PNK if ch else GRN}" stroke="{BLK}" stroke-width="6"/>' + txt(x + 31, 654, str(m), 34, WHT)
        out += grp(x + 31, 640, pop(t, 0.15 + k * 0.05, 0.25), g)
    out += grp(540, 560, pop(t, 0.2), txt(540, 572, "月", 34, BLK))
    out += grp(540, 775, pop(t, 0.25 * T), pill(540, 775, "9月から翌年8月まで同じ", 44, 640, GRN))
    out += grp(540, 920, pop(t, t2 + 0.2), pill(540, 920, "大きく変わると途中で見直す", 44, 700, PNK))
    return out


def d2(t, T):
    out = head(t, "条件は3か月の平均で", 80, "ランクが2つ以上動く", 92)
    base = 965
    hs = [230, 265, 255]
    for k, h in enumerate(hs):
        tk = 0.1 * T + k * 0.1 * T
        p = prog(t, tk, 0.4)
        x = 125 + k * 105
        if p > 0:
            out += f'<rect x="{x}" y="{base-h*p:.1f}" width="85" height="{h*p:.1f}" rx="8" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>'
            out += grp(x + 42, base - 30, pop(t, tk + 0.2, 0.25), txt(x + 42, base - 22, f"{k+1}", 44, BLK))
    out += f'<line x1="105" y1="{base+4}" x2="450" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    ta = 0.42 * T
    q = prog(t, ta, 0.5)
    if q > 0:
        out += f'<line x1="105" y1="{base-250}" x2="{105+345*q:.1f}" y2="{base-250}" stroke="{PNK}" stroke-width="10" stroke-dasharray="18 12"/>'
    out += grp(278, 640, pop(t, ta + 0.2), pill(278, 640, "3か月の平均", 40, 330, PNK))
    # rank ladder: marker climbs two steps
    t2 = 0.6 * T
    pos = 1 + 2 * prog(t, t2, 0.8)
    for k in range(5):
        y = 905 - k * 68
        w = 180 + k * 40
        out += grp(740, y + 28, pop(t, 0.15 + k * 0.06, 0.25), f'<rect x="{560}" y="{y}" width="{w}" height="56" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>')
    my = 905 - pos * 68
    wm = 180 + pos * 40
    out += grp(740, my + 28, pop(t, 0.5, 0.25), f'<rect x="560" y="{my:.1f}" width="{wm:.1f}" height="56" rx="8" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>' + txt(650, my + 42, "保険料", 34, WHT))
    out += grp(820, 575, pop(t, t2 + 0.7), pill(820, 575, "2つ以上", 46, 260, RED))
    return out


def d3(t, T):
    out = head(t, "4月に昇給した人は", 80, "7月から変わる", 120)
    labs = ["4月", "5月", "6月", "7月"]
    for k, lab in enumerate(labs):
        cx = 200 + k * 220
        tk = 0.1 * T + k * 0.1 * T if k < 3 else 0.62 * T
        bo = 1 + 0.06 * abs(math.sin(t * 6)) if (k == 3 and t > tk) else 1
        out += mcal(cx, 680, lab, GLD if k < 3 else PNK, pop(t, tk) * bo)
    tb = 0.42 * T
    q = prog(t, tb, 0.5)
    if q > 0:
        out += f'<path d="M110 800 L110 824 L{110+620*q:.1f} 824 L{110+620*q:.1f} 800" fill="none" stroke="{BLK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    out += grp(420, 895, pop(t, tb + 0.3), pill(420, 895, "3か月の平均を見る", 42, 480))
    out += grp(860, 895, pop(t, 0.62 * T + 0.3), pill(860, 895, "ここから", 42, 240, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし残業代だけ", 80, "ふえた場合は対象外", 96)
    t1, t2 = 0.12 * T, 0.55 * T
    dy = 8 * math.sin(t * 6)
    a = txt(310, 650, "残業代だけ", 54, BLK) + arrow(310, 760 + dy, GLD)
    out += grp(310, 700, pop(t, t1), card(110, 570, 400, 270, a))
    out += grp(310, 720, pop(t, t1 + 0.5), batsu(310, 765, 62, 20))
    out += grp(310, 910, pop(t, t1 + 0.7), pill(310, 910, "対象外", 46, 260, RED))
    b = txt(770, 650, "基本給が下がる", 50, BLK) + arrow(770, 750 - dy, BLU, up=False)
    out += grp(770, 700, pop(t, t2), card(570, 570, 400, 270, b))
    out += grp(770, 910, pop(t, t2 + 0.5), pill(770, 910, "保険料も下がる", 44, 380, GRN))
    return out


def d5(t, T):
    out = head(t, "昇給したあとは", 80, "給与明細をチェック", 96)
    x, y = 330, 545
    g = f'<rect x="{x}" y="{y}" width="420" height="300" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(x + 210, y + 58, "給与明細", 44, BLK)
    for k in range(3):
        yy = y + 100 + k * 62
        hl = k == 1
        bl = 0.5 + 0.5 * abs(math.sin(t * 6)) if hl else 1
        g += f'<rect x="{x+30}" y="{yy}" width="360" height="48" rx="8" fill="{PNK if hl else "#EEE"}" opacity="{bl:.2f}"/>'
        g += txt(x + 46, yy + 36, "社会保険料" if hl else ("基本給" if k == 0 else "所得税"), 34, WHT if hl else BLK, "start")
    out += grp(540, 695, pop(t, 0.2), g)
    out += monster(880, 720 - 12 * abs(math.sin(t * 5)), GRN, t, 0.5 * pop(t, 0.35))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["給料が大きく上がると、4か月目から、社会保険料も変わります。"], cap="4か月目から変わる", note="※条件にあてはまる場合（随時改定）", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.22", "tick"), ("f0.34", "tick"), ("f0.5", "ding"), ("f0.5+0.2", "chomp")]),
    dict(narr=["見直しはふつう、ねん1回。", "でも、給料が大きく変わると、途中でも見直し。"], cap="途中で見直すことがある", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.25", "pop"), ("f0.55", "swish"), ("f0.55+0.2", "ding")]),
    dict(narr=["条件は、基本給や手当が変わり、3か月の平均で、ランクが2つ以上動くこと。"], cap="ランクが2つ以上動く", note="※ランク＝等級。出勤日数などの条件もあり", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.2", "tick"), ("f0.3", "tick"), ("f0.42", "swish"), ("f0.6", "pop"), ("f0.6+0.7", "ding")]),
    dict(narr=["4月に昇給なら、4月から6月の平均を見て、7月から。"], cap="4月昇給なら7月から", note="※昇給後の給料を4月に受け取った場合", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.2", "pop"), ("f0.3", "pop"), ("f0.42", "swish"), ("f0.62", "ding")]),
    dict(narr=["ただし、残業代だけふえても対象外。", "基本給が大きく下がれば、保険料も下がる。"], cap="下がるときも同じしくみ", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.12+0.5", "drop"), ("f0.55", "pop"), ("f0.55+0.5", "ding")]),
    dict(narr=["昇給のあとは、給与明細をチェック。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v137_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v137_zuijikaitei.mp4")
