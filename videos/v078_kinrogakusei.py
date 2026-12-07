"""#078 勤労学生控除 — はたらく学生は所得から27万円・条件（学生／給与など勤労の所得がある／令和8年分は合計所得89万円以下＝給与だけなら年収163万円以下／勤労以外の所得10万円以下）・所得から引く控除で税金が27万円へるのではない・親の扶養は別基準（令和8年分 合計所得62万円以下）・手続きは扶養控除等申告書。
Sources (fetched 2026-12-07):
国税庁 No.1175 勤労学生控除（令和8年4月1日現在法令等・控除額27万円・3つの要件・注：令和8年分から89万円以下・扶養控除等申告書）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1175.htm
国税庁 令和8年分 年末調整Q&A 問5（合計所得金額89万円以下〈給与所得だけの場合は給与の収入金額163万円以下〉・控除額27万円）
  https://www.nta.go.jp/publication/pamph/gensen/nencho2026/qa.htm
国税庁 No.1180 扶養控除（注：令和8年分から扶養親族の合計所得金額は62万円以下）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1180.htm
国税庁 給与所得者（従業員）の方へ（令和8年分）（特定親族特別控除：19歳以上23歳未満・合計所得62万円超123万円以下）
  https://www.nta.go.jp/users/gensen/nencho/index/kyuyosyotokusya.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def gradcap(cx, cy, s=1.0):
    """Original mortarboard cap, ~220px wide at s=1."""
    g = (f'<path d="M{cx-70} {cy+10} L{cx-70} {cy+62} Q{cx} {cy+100} {cx+70} {cy+62} L{cx+70} {cy+10} Z" fill="{BLK}"/>'
         f'<polygon points="{cx-110},{cy} {cx},{cy-48} {cx+110},{cy} {cx},{cy+48}" fill="{BLK}" stroke="{WHT}" stroke-width="6" stroke-linejoin="round"/>'
         f'<line x1="{cx}" y1="{cy}" x2="{cx+92}" y2="{cy+8}" stroke="{GLD}" stroke-width="7" stroke-linecap="round"/>'
         f'<line x1="{cx+92}" y1="{cy+8}" x2="{cx+92}" y2="{cy+70}" stroke="{GLD}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx+92}" cy="{cy+78}" r="13" fill="{GLD}" stroke="{BLK}" stroke-width="4"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "バイトしてる学生は", 84, "27万円 引ける", 120)
    t0 = 0.45 * T
    p = prog(t, t0, 0.9)
    out += txt(150, 590, "所得", 46, BLK, "start")
    out += hbar(150, 610, 550, GLD, 110)
    chunk = hbar(700, 610, 230, PNK, 110) + txt(815, 684, "27万", 52, WHT)
    out += grp(815, 665 + 100 * p, 1, chunk, rot=12 * p, op=1 - 0.6 * p)
    out += f'<rect x="700" y="610" width="230" height="110" rx="8" fill="none" stroke="{BLK}" stroke-width="5" stroke-dasharray="14 10"/>' if p > 0 else ""
    out += gradcap(215, 870 - 10 * abs(math.sin(t * 5)), 0.9 * pop(t, 0.2))
    out += grp(640, 920, pop(t, t0 + 0.5), txt(640, 965, "−27万円", 112, PNK))
    return out


def d1(t, T):
    out = head(t, "条件は", 84, "学生＋はたらく", 110)
    t1, t2 = 0.15 * T, 0.45 * T
    c1 = card(100, 580, 380, 300, icon("school", 225, 610) + txt(290, 840, "学生", 64))
    c2 = card(600, 580, 380, 300, icon("wallet", 725, 610) + txt(790, 840, "給料がある", 60))
    out += grp(290, 730, pop(t, t1), c1) + grp(790, 730, pop(t, t2), c2)
    out += grp(540, 730, pop(t, t2 - 0.15) * (1 + 0.08 * math.sin(t * 8)), txt(540, 765, "＋", 100, PNK))
    out += grp(540, 945, pop(t, 0.75 * T), pill(540, 945, "かせぎに上限あり", 48, 520, PNK))
    return out


def d2(t, T):
    out = head(t, "バイト代だけなら", 84, "年収163万円まで", 104)
    x0, sc, y = 130, 4.1, 640
    p = prog(t, 0.2 * T, 0.5 * T)
    v = 163 * p
    out += f'<rect x="{x0}" y="{y}" width="{200*sc:.0f}" height="90" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    out += f'<rect x="{x0+163*sc:.0f}" y="{y+4}" width="{37*sc-4:.0f}" height="82" fill="{GRY}"/>'
    if v > 1:
        out += f'<rect x="{x0+4}" y="{y+4}" width="{v*sc-4:.1f}" height="82" rx="8" fill="{GRN}"/>'
    for k in (0, 50, 100, 150, 200):
        out += f'<line x1="{x0+k*sc:.0f}" y1="{y+90}" x2="{x0+k*sc:.0f}" y2="{y+112}" stroke="{BLK}" stroke-width="6"/>' + txt(x0 + k * sc, y + 150, f"{k}万", 34)
    xm = x0 + 163 * sc
    out += grp(xm, y - 30, pop(t, 0.2 * T + 0.5 * T), f'<line x1="{xm:.0f}" y1="{y-16}" x2="{xm:.0f}" y2="{y+104}" stroke="{PNK}" stroke-width="10" stroke-linecap="round"/>' + pill(xm, y - 52, "ここまで", 36, 200, PNK))
    out += grp(900, y + 45, pop(t, 0.2 * T + 0.5 * T + 0.2, 0.3), txt(x0 + 181.5 * sc, y + 58, "対象外", 30, BLK))
    out += grp(540, 900, pop(t, 0.2), txt(540, 950, f"{int(round(v))}万円", 150, PNK if p >= 1 else BLK))
    return out


def d3(t, T):
    out = head(t, "27万円は", 84, "所得から引く", 130)
    p = prog(t, 0.25 * T, 0.8)
    q = prog(t, 0.55 * T, 0.8)
    out += txt(130, 596, "税金のかかる所得", 44, BLK, "start")
    out += hbar(130, 612, 600 - 180 * p, GLD)
    if 0 < p:
        out += f'<rect x="{730-180*p:.1f}" y="612" width="{180*p:.1f}" height="62" rx="8" fill="none" stroke="{PNK}" stroke-width="6" stroke-dasharray="12 8"/>'
        out += grp(640, 643, pop(t, 0.25 * T + 0.3, 0.3), txt(640, 660, "−27万", 44, PNK))
    out += grp(540, 730, pop(t, 0.5 * T, 0.3), f'<polygon points="500,700 580,700 540,752" fill="{BLK}"/>')
    out += grp(250, 800, pop(t, 0.5 * T, 0.3), txt(130, 806, "所得税", 44, BLK, "start"))
    out += hbar(130, 822, (210 - 70 * q) * clamp((t - 0.5 * T) / 0.2), RED) if t > 0.5 * T else ""
    out += grp(520, 853, pop(t, 0.55 * T + 0.6, 0.3), txt(380, 872, "少しへる", 52, RED, "start"))
    out += monster(850, 800 - 8 * abs(math.sin(t * 5)), RED, t, 0.6 * pop(t, 0.4 * T))
    out += grp(450, 955, pop(t, 0.78 * T), pill(450, 955, "へる税金は27万円より小さい", 38, 620))
    return out


def d4(t, T):
    out = head(t, "ただし親の扶養は", 84, "べつの基準", 130)
    x0, sc = 130, 7.0
    rows = [("本人の控除", 89, GRN, "所得89万円まで", 0.12 * T, 575), ("親の扶養", 62, BLU, "所得62万円まで", 0.4 * T, 745)]
    for lab, v, col, val, t0, y in rows:
        out += grp(260, y + 24, pop(t, t0, 0.3), pill(260, y + 24, lab, 40, 280))
        out += hbar(x0, y + 78, v * sc * prog(t, t0 + 0.15, 0.6), col)
        out += grp(700, y + 24, pop(t, t0 + 0.6, 0.3), txt(430, y + 40, val, 48, BLK, "start"))
    t2 = 0.4 * T + 0.9
    if t > t2:
        op = 0.55 + 0.45 * math.sin((t - t2) * 9) ** 2
        out += f'<rect x="{x0+62*sc:.0f}" y="823" width="{27*sc:.0f}" height="62" rx="8" fill="{PNK}" opacity="{op:.2f}" stroke="{BLK}" stroke-width="6"/>'
    out += grp(540, 955, pop(t, t2 + 0.2), pill(540, 955, "この間は親の控除が変わる", 42, 640, PNK))
    return out


def d5(t, T):
    out = head(t, "手続きは", 90, "バイト先の書類で", 104)
    doc = card(390, 545, 300, 300)
    doc += f'<rect x="390" y="545" width="300" height="64" rx="20" fill="{BLK}"/>' + txt(540, 592, "申告書", 40, WHT)
    for k in range(3):
        w = 200 * prog(t, 0.3 + k * 0.2, 0.4)
        doc += f'<line x1="430" y1="{655+k*55}" x2="{430+w:.1f}" y2="{655+k*55}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>' if w > 1 else ""
    out += grp(540, 695, pop(t, 0.15), doc)
    ck = f'<circle cx="690" cy="800" r="50" fill="{PNK}" stroke="{BLK}" stroke-width="7"/><path d="M664 800 L684 822 L720 776" fill="none" stroke="{WHT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    out += grp(690, 800, pop(t, 0.95), ck)
    out += gradcap(250, 690 - 10 * abs(math.sin(t * 5)), 0.8 * pop(t, 0.3))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["バイトをする学生は、所得から27万円引けます。", "きんろう学生控除です。"], cap="勤労学生控除は27万円", draw=d0,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "drop"), ("f0.45+0.5", "ding")]),
    dict(narr=["条件は、学生で、はたらいて得た給料などがあること。"], cap="学生で給料がある人", note="※大学・高校・一定の専修学校など", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.15", "pop"), ("f0.45", "pop"), ("f0.75", "pop")]),
    dict(narr=["令和8年分は、バイト代だけなら、年収163万円までが対象です。"], cap="年収163万円まで", note="※給与だけの場合（合計所得89万円以下）", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.2", "swish"), ("f0.7", "ding")]),
    dict(narr=["27万円は、所得から引きます。", "税金が27万円へるのではありません。"], cap="税金が27万へるのではない", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.25", "tick"), ("f0.4", "pop"), ("f0.55", "tick"), ("f0.78", "pop")]),
    dict(narr=["ただし、親の扶養は、べつの基準。", "かせぎがふえると、親の控除が変わることも。"], cap="親の扶養は別のルール", note="※令和8年分・19〜22歳は別の控除あり", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "tick"), ("f0.4", "tick"), ("f0.4+1.1", "pop")]),
    dict(narr=["手続きは、バイト先に出す申告書で。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.95, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v078_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v078_kinrogakusei.mp4")
