"""#091 国民年金保険料の前納割引（令和8年度）— 毎月納付 月17,920円。口座振替の前納：6カ月前納 106,300円（割引1,220円）・
1年前納 210,530円（割引4,510円）・2年前納 417,150円（割引17,370円）。納付書・クレジットカード：6カ月 870円／1年 3,820円／2年 16,010円の割引。
当月末振替（早割）：月17,860円（60円割引）。2年前納の割引額は令和8・9年度を毎月納付した合計434,520円との差額。
口座振替で直近の4月から2年前納を始めるなら「2年前納（4月開始）」を2月末（必着）までに申出。
Sources (fetched 2026-12-11):
日本年金機構 国民年金保険料の前納（更新日 2026年9月4日）
  https://www.nenkin.go.jp/service/kokunen/hokenryo/zenno.html
日本年金機構 口座振替でのお支払い（更新日 2026年9月4日）
  https://www.nenkin.go.jp/service/kokunen/hokenryo/kozafurikae.html
日本年金機構 第1号被保険者（自営業者・農業者・学生・無職の方など）
  https://www.nenkin.go.jp/service/yougo/tagyo/dai1hihokensha.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def tag(cx, cy, text, size=70, w=520):
    """Price tag with a string hole."""
    h = size * 1.9
    return (f'<path d="M{cx-w/2+50} {cy-h/2} L{cx+w/2} {cy-h/2} L{cx+w/2} {cy+h/2} L{cx-w/2+50} {cy+h/2} L{cx-w/2} {cy} Z" fill="{PNK}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="{cx-w/2+52}" cy="{cy}" r="13" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>' + txt(cx + 30, cy + size * 0.36, text, size, WHT))


def slip(x, y, w=380, h=250):
    """Payment slip."""
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<rect x="{x}" y="{y}" width="{w}" height="62" rx="14" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(x + w / 2, y + 46, "国民年金", 40, WHT)
    for k in range(3):
        g += f'<line x1="{x+34}" y1="{y+108+k*46}" x2="{x+w-34-k*70}" y2="{y+108+k*46}" stroke="{BLK}" stroke-width="8" stroke-linecap="round" opacity="0.3"/>'
    return g


def d0(t, T):
    out = head(t, "国民年金 まとめ払いで", 82, "17,370円引き", 120)
    tm = 0.38 * T
    p = prog(t, tm, 0.8)
    for k in range(24):
        x0, y0 = 150 + (k % 12) * 71, 600 + (k // 12) * 90
        x1, y1 = 310 + (k % 6) * 14, 760 - (k // 6) * 22
        x, y = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
        out += grp(x, y, pop(t, 0.1 + k * 0.012, 0.2), coin(x, y, 32))
    out += grp(690, 730, pop(t, tm + 0.8) * (1 + 0.04 * math.sin(t * 8)), tag(690, 730, "−17,370円", 72, 520), rot=-5)
    out += grp(540, 930, pop(t, tm + 0.3), pill(540, 930, "2年分＝24か月分を先に払う", 46, 700))
    return out


def d1(t, T):
    out = head(t, "自分で納める人は", 88, "毎月17,920円", 116)
    out += grp(300, 700, pop(t, 0.15), slip(110, 575))
    p = prog(t, 0.3 * T, 0.8)
    out += grp(300, 900, pop(t, 0.3 * T, 0.3), txt(300, 925, f"{int(round(17920*p/10)*10):,}円", 84, PNK if p >= 1 else BLK))
    for k, lab in enumerate(("自営業", "学生", "無職の人")):
        out += grp(760, 630 + k * 135, pop(t, 0.15 * T + k * 0.3), pill(760, 630 + k * 135, lab, 54, 360))
    return out


def d2(t, T):
    out = head(t, "まとめるほど", 88, "割引が大きい", 124)
    rows = [("6か月分", 1220, "1,220円", BLU, 0.08 * T), ("1年分", 4510, "4,510円", GRN, 0.3 * T), ("2年分", 17370, "17,370円", PNK, 0.55 * T)]
    for k, (lab, v, val, col, t0) in enumerate(rows):
        y = 560 + k * 148
        w = v / 17370 * 500
        out += grp(210, y + 85, pop(t, t0, 0.3), txt(120, y + 104, lab, 52, BLK, "start"))
        out += hbar(340, y + 50, w * prog(t, t0 + 0.15, 0.7), col, 74)
        if k < 2:
            out += grp(340 + w + 120, y + 87, pop(t, t0 + 0.6, 0.3), txt(340 + w + 22, y + 108, val, 58, BLK, "start"))
        else:
            out += grp(590, y + 87, pop(t, t0 + 0.7, 0.3), txt(590, y + 107, val, 58, WHT))
    return out


def d3(t, T):
    out = head(t, "毎月払いでも", 88, "早割で月60円引き", 100)
    tm = 0.35 * T
    p = prog(t, tm, 0.8)
    for k, lab in enumerate(("今月", "来月")):
        x = 130 + k * 420
        c = card(x, 570, 400, 250, f'<rect x="{x}" y="570" width="400" height="70" rx="20" fill="{BLK}"/>' + txt(x + 200, 622, lab, 46, WHT)
                 + txt(x + 290, 790, "月末", 44, BLK if k else PNK))
        out += grp(x + 200, 695, pop(t, 0.1 + k * 0.12), c)
    cx = 670 - 420 * p
    out += grp(cx, 715, pop(t, 0.3, 0.3), coin(cx, 715 - 40 * math.sin(math.pi * p), 46))
    out += grp(540, 870, pop(t, 0.3, 0.3), txt(540, 885, "引き落としを1か月早く", 50))
    out += grp(540, 955, pop(t, tm + 0.8), tag(540, 955, "月 −60円", 52, 420))
    return out


def d4(t, T):
    out = head(t, "ただし2年分は", 88, "約41万7千円を一度に", 88)
    out += grp(250, 760, pop(t, 0.15), card(120, 600, 260, 330, icon("wallet", 185, 640) + txt(250, 880, "口座", 60)))
    td = 0.3 * T
    for k in range(6):
        tk = td + k * 0.14
        p = clamp((t - tk) / 0.5)
        if p <= 0:
            continue
        x, y = 380 + 190 * p, 700 - 120 * math.sin(math.pi * p) + 60 * p
        out += grp(x, y, 1, coin(x, y, 36), op=1 - p ** 4)
    p2 = prog(t, td, 1.2)
    out += grp(710, 740, pop(t, td, 0.3), txt(710, 770, f"{int(round(417150*p2/10)*10):,}円", 92, PNK if p2 >= 1 else BLK))
    out += grp(710, 900, pop(t, td + 1.2), pill(710, 900, "2年分を一度に", 52, 440))
    return out


def d5(t, T):
    out = head(t, "4月から始めるなら", 84, "申込みは2月末まで", 96)
    c = (f'<rect x="150" y="560" width="300" height="290" rx="20" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="150" y="560" width="300" height="84" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(300, 624, "2月", 60, WHT)
         + txt(300, 800, "末", 130))
    out += grp(300, 705, pop(t, 0.15), c, rot=-4)
    r = 96 * prog(t, 0.6, 0.4)
    out += f'<circle cx="300" cy="752" r="{r:.1f}" fill="none" stroke="{PNK}" stroke-width="12"/>' if r > 1 else ""
    for k in range(3):
        x = 600 + k * 130
        out += grp(x, 700, pop(t, 0.35 + k * 0.12, 0.3), coin(x, 700 - 16 * abs(math.sin(t * 5 + k * 0.7)), 52))
    return out + follow(t, 0.45 * T)


N8 = "※令和8年度・口座振替の場合"
SCENES = [
    dict(narr=["国民年金は、2年分まとめて払うと、17,370円安くなります。"], cap="2年前納の割引額", note=N8, draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "tick"), ("f0.38", "swish"), ("f0.38+0.8", "ding")]),
    dict(narr=["自分で納める人の保険料は、毎月17,920円。"], cap="月17,920円", note="※令和8年度の国民年金保険料", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.15", "pop"), ("f0.15+0.3", "pop"), ("f0.15+0.6", "pop"), ("f0.3+0.8", "ding")]),
    dict(narr=["割引は、半年分で1,220円、1年分で4,510円。"], cap="前納の割引額", note=N8, draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.3", "tick"), ("f0.55", "tick"), ("f0.55+0.7", "ding")]),
    dict(narr=["毎月払いでも、早割なら月60円引き。"], cap="早割は月60円引き", note="※口座振替の当月末振替（令和8年度）", draw=d3,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), (0.22, "pop"), ("f0.35", "swish"), ("f0.35+0.8", "ding")]),
    dict(narr=["ただし2年分は、約41万7千円を一度に払います。"], cap="一度に払う金額は大きい", note="※令和8年度・口座振替の2年前納", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "drop"), ("f0.3+1.2", "ding")]),
    dict(narr=["4月から始める2年前納は、申込みが2月末まで。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", note="※口座振替の2年前納（4月開始）", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.6, "swish"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v091_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v091_zenno.mp4")
