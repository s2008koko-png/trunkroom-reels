"""#090 会社の食事補助と税金 — 役員や使用人に支給する食事は、(1)本人が食事の価額の半分以上を負担、(2)〈食事の価額−本人負担〉が
1か月当たり7,500円（消費税等を除く）以下、の2つをどちらも満たせば給与として課税されない。満たさないと差額が給与として課税。
国税庁の計算例：食事の価額13,000円・本人負担6,000円 → (1)を満たさず差額7,000円が課税。
現金で食事代を補助すると、深夜勤務者の夜食代（1食650円〈税抜〉以下）を除き、補助の全額が給与として課税。残業・宿日直の食事は無料でも課税しなくてよい。
Sources (fetched 2026-12-11):
国税庁 No.2594 食事を支給したとき（令和8年4月1日現在法令等）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2594.htm
国税庁 食事を支給したときの非課税限度額の判定
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2594-1.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def bento(cx, cy, s=1.0, rot=0.0):
    """Original lunch box ~300x210."""
    g = (f'<rect x="{cx-150}" y="{cy-105}" width="300" height="210" rx="26" fill="{BLK}"/>'
         f'<rect x="{cx-132}" y="{cy-87}" width="150" height="174" rx="12" fill="{WHT}"/>'
         f'<circle cx="{cx-57}" cy="{cy}" r="24" fill="#E0312F"/>'
         f'<rect x="{cx+30}" y="{cy-87}" width="102" height="80" rx="12" fill="{GRN}"/>'
         f'<rect x="{cx+30}" y="{cy+7}" width="102" height="80" rx="12" fill="{RED}"/>'
         f'<circle cx="{cx+62}" cy="{cy-47}" r="16" fill="#1E9E63"/><circle cx="{cx+98}" cy="{cy-47}" r="16" fill="#1E9E63"/>'
         f'<rect x="{cx+46}" y="{cy+30}" width="70" height="34" rx="17" fill="{GLD}"/>')
    return grp(cx, cy, s, g, rot=rot)


def mark(cx, cy, ok, r=50):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRN if ok else PNK}" stroke="{BLK}" stroke-width="6"/>'
            + txt(cx, cy + r * 0.46, "○" if ok else "×", r * 1.35, WHT))


def d0(t, T):
    out = head(t, "会社の食事補助", 100, "月7,500円まで非課税", 84)
    out += bento(280, 740 - 12 * abs(math.sin(t * 5)), pop(t, 0.15), rot=-6)
    tf = 0.4 * T
    p = prog(t, tf, 0.9)
    val = int(round(7500 * p / 100) * 100)
    out += grp(700, 700, pop(t, tf, 0.3), txt(700, 740, f"{val:,}円", 124, PNK if p >= 1 else BLK))
    out += grp(700, 880, pop(t, tf + 0.9), pill(700, 880, "まで税金なし", 56, 470))
    return out


def d1(t, T):
    out = head(t, "条件①", 84, "半分以上を自分で払う", 88)
    x0, w, y = 130, 820, 640
    out += grp(540, 585, pop(t, 0.15, 0.3), txt(540, 600, "食事のねだん", 50))
    out += f'<rect x="{x0}" y="{y}" width="{w}" height="130" rx="14" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
    p = prog(t, 0.3 * T, 1.0)
    out += f'<rect x="{x0+4}" y="{y+4}" width="{(w*0.56-4)*p:.1f}" height="122" rx="10" fill="{BLU}"/>' if p > 0 else ""
    out += f'<line x1="{x0+w/2}" y1="{y-22}" x2="{x0+w/2}" y2="{y+152}" stroke="{PNK}" stroke-width="10" stroke-dasharray="18 12"/>'
    out += grp(x0 + w / 2, y + 200, pop(t, 0.2), txt(x0 + w / 2, y + 208, "半分", 52, PNK))
    out += grp(x0 + 200, y + 65, pop(t, 0.3 * T + 0.5, 0.3), txt(x0 + 200, y + 86, "自分", 64, WHT))
    out += grp(x0 + 660, y + 65, pop(t, 0.25, 0.3), txt(x0 + 660, y + 86, "会社", 64, BLK))
    out += grp(880, 900, pop(t, 0.3 * T + 1.0), mark(880, 900, True, 62))
    return out


def d2(t, T):
    out = head(t, "条件②", 84, "会社の分は月7,500円以下", 72)
    bx, by, bw, bh = 150, 550, 230, 440
    out += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    p = prog(t, 0.25 * T, 1.2)
    fh = (bh - 8) * 0.78 * p
    out += f'<rect x="{bx+4}" y="{by+bh-4-fh:.1f}" width="{bw-8}" height="{fh:.1f}" rx="12" fill="{GLD}"/>' if p > 0 else ""
    ly = by + bh - 4 - (bh - 8) * 0.86
    out += f'<line x1="{bx-30}" y1="{ly:.0f}" x2="{bx+bw+30}" y2="{ly:.0f}" stroke="{PNK}" stroke-width="10" stroke-dasharray="18 12"/>'
    out += grp(bx + bw / 2, by + bh - 80, pop(t, 0.25 * T + 0.4, 0.3), coin(bx + bw / 2, by + bh - 80 - 8 * abs(math.sin(t * 5)), 52))
    out += grp(680, 620, pop(t, 0.2), txt(440, 640, "← 月7,500円", 78, PNK, "start"))
    out += grp(680, 780, pop(t, 0.25 * T + 0.6), txt(680, 800, "会社が出す分", 68))
    out += grp(680, 910, pop(t, 0.25 * T + 1.2), mark(680, 910, True, 62))
    return out


def d3(t, T):
    out = head(t, "半分に足りないと", 88, "差額に課税", 124)
    x0, w, y = 130, 650, 660
    tb = 0.5 * T
    hit = t > tb
    wa = w * 6000 / 13000
    out += grp(455, 600, pop(t, 0.15, 0.3), txt(455, 615, "食事 13,000円", 54))
    out += f'<rect x="{x0}" y="{y}" width="{w}" height="120" rx="14" fill="{RED if hit else GLD}" stroke="{BLK}" stroke-width="8"/>'
    out += f'<rect x="{x0+4}" y="{y+4}" width="{wa*prog(t, 0.3, 0.6):.1f}" height="112" rx="10" fill="{BLU}"/>'
    out += f'<line x1="{x0+w/2}" y1="{y-20}" x2="{x0+w/2}" y2="{y+140}" stroke="{PNK}" stroke-width="10" stroke-dasharray="18 12"/>'
    out += grp(x0 + wa / 2, y + 60, pop(t, 0.6, 0.3), txt(x0 + wa / 2, y + 78, "6,000円", 52, WHT))
    out += grp(x0 + wa + (w - wa) / 2, y + 60, pop(t, 0.9, 0.3), txt(x0 + wa + (w - wa) / 2, y + 78, "7,000円", 52, WHT if hit else BLK))
    out += grp(x0 + wa / 2, y + 180, pop(t, 0.6, 0.3), txt(x0 + wa / 2, y + 190, "自分", 46))
    out += grp(x0 + wa + (w - wa) / 2, y + 180, pop(t, 0.9, 0.3), txt(x0 + wa + (w - wa) / 2, y + 190, "会社", 46))
    out += monster(885, 720 - 10 * abs(math.sin(t * 5)), RED, t, 0.6 * pop(t, tb))
    out += grp(455, 950, pop(t, tb + 0.4), pill(455, 950, "7,000円が給料あつかい", 50, 640, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし現金でもらうと", 84, "ぜんぶ課税", 124)
    t0, t1 = 0.1 * T, 0.45 * T
    a = card(110, 560, 410, 300, bento(315, 690, 0.8) + txt(315, 838, "食事そのもの", 50))
    out += grp(315, 710, pop(t, t0), a)
    out += grp(315, 925, pop(t, t0 + 0.4), mark(315, 925, True, 56))
    env = (f'<rect x="-120" y="-70" width="240" height="140" rx="12" fill="#F6E7C8" stroke="{BLK}" stroke-width="7"/>'
           f'<path d="M-120 -64 L0 20 L120 -64" fill="none" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')
    b = card(560, 560, 410, 300, f'<g transform="translate(765,672)">{env}</g>' + coin(765, 700, 40) + txt(765, 838, "現金", 50))
    out += grp(765, 710, pop(t, t1), b)
    out += grp(765, 925, pop(t, t1 + 0.4), mark(765, 925, False, 56))
    return out


def d5(t, T):
    out = head(t, "食事の補助は", 88, "条件2つで非課税", 100)
    out += bento(330, 700 - 18 * abs(math.sin(t * 5)), 0.85 * pop(t, 0.2), rot=-5)
    for k in range(2):
        x = 640 + k * 150
        out += grp(x, 700, pop(t, 0.35 + k * 0.15, 0.3), mark(x, 700 - 18 * abs(math.sin(t * 5 + 1 + k)), True, 60))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["会社が出す食事の補助は、月7,500円まで、税金がかかりません。"], cap="食事補助は条件つき非課税", csize=58, note="※会社の負担分・税抜き・条件は2つ", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "swish"), ("f0.4+0.9", "ding")]),
    dict(narr=["条件は2つ。", "1つめは、食事代の半分以上を、自分で払うこと。"], cap="半分以上は自分で払う", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.3", "swish"), ("f0.3+1.0", "ding")]),
    dict(narr=["2つめは、会社が出す分が、月7,500円以下であること。"], cap="会社の分は月7,500円以下", csize=58, note="※消費税をのぞいた金額で判定", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.25", "swish"), ("f0.25+1.2", "ding")]),
    dict(narr=["たとえば13,000円の食事で、自分が6,000円だと、半分に足りません。", "差額の7,000円が、給料として課税されます。"],
         cap="差額7,000円に課税", note="※国税庁の計算例（1か月分）", draw=d3,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), (0.9, "tick"), ("f0.5", "pop"), ("f0.5+0.3", "chomp")]),
    dict(narr=["ただし、現金でもらう食事代は、原則ぜんぶ課税です。"], cap="現金の補助は課税", note="※深夜勤務の夜食代（1食650円以下）は別", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.1+0.4", "ding"), ("f0.45", "pop"), ("f0.45+0.4", "drop")]),
    dict(narr=["食事の補助は、条件2つで非課税。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v090_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v090_shokuji.mp4")
