"""#103 高年齢雇用継続給付（雇用保険）— 60歳以上65歳未満の一般被保険者で、被保険者であった期間が5年以上あり、
60歳以後の賃金が60歳時点の賃金月額の75%未満に下がった人に支給。
令和7年4月1日以降に受給資格要件を満たした人：低下率64%以下なら支給対象月の賃金の10%、
64%超75%未満は逓減（例：低下率70%で支給率4.16%）、75%以上は支給なし。
（令和7年3月31日以前に要件を満たした人は最大15%・61%以下）
パンフレットの例：賃金月額30万円 → 賃金18万円（低下率60%）→ 18万円×10%＝18,000円。
支給期間：60歳に到達した月から65歳に達する月まで。申請は原則事業主経由でハローワークへ（本人申請も可）。
老齢厚生年金を受けている場合、給付額に応じて年金の一部が支給停止される場合がある。
Sources (fetched 2026-12-15):
厚生労働省 高年齢雇用継続給付の内容及び支給申請手続について（PL080801・金額は令和9年7月31日まで）
  https://www.mhlw.go.jp/content/11600000/001741882.pdf
厚生労働省 Q&A〜高年齢雇用継続給付〜
  https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000158464.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#9A9A9A"


def stamp(cx, cy, text, size=76, w=440, col=PNK):
    h = size * 1.7
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="16" fill="{WHT}" stroke="{col}" stroke-width="12"/>'
            + txt(cx, cy + size * 0.36, text, size, col))


def check(cx, cy, p, r=36):
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
    a, b, c = (cx - 17, cy + 2), (cx - 4, cy + 15), (cx + 19, cy - 13)
    q1, q2 = clamp(p * 2), clamp(p * 2 - 1)
    if q1 > 0:
        g += f'<line x1="{a[0]}" y1="{a[1]}" x2="{a[0]+(b[0]-a[0])*q1:.1f}" y2="{a[1]+(b[1]-a[1])*q1:.1f}" stroke="{WHT}" stroke-width="10" stroke-linecap="round"/>'
    if q2 > 0:
        g += f'<line x1="{b[0]}" y1="{b[1]}" x2="{b[0]+(c[0]-b[0])*q2:.1f}" y2="{b[1]+(c[1]-b[1])*q2:.1f}" stroke="{WHT}" stroke-width="10" stroke-linecap="round"/>'
    return g


def row(t, t0, y, text, hi=False):
    g = (f'<rect x="120" y="{y-56}" width="840" height="112" rx="22" fill="{WHT}" stroke="{PNK if hi else BLK}" stroke-width="{12 if hi else 8}"/>'
         + txt(260, y + 19, text, 54, BLK, "start") + check(190, y, prog(t, t0 + 0.25, 0.35)))
    return grp(540, y, pop(t, t0, 0.3), g)


def building(x, y, col, lab, w=240, h=230):
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(2):
        for c in range(3):
            g += f'<rect x="{x+28+c*68}" y="{y+28+r*62}" width="46" height="40" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{x+w/2-28}" y="{y+h-70}" width="56" height="70" fill="{BLK}"/>'
    return g + pill(x + w / 2, y - 46, lab, 38, w + 50)


def sheet(cx, cy, rot=0.0, s=1.0):
    g = f'<rect x="{cx-45}" y="{cy-58}" width="90" height="116" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(3):
        g += f'<line x1="{cx-26}" y1="{cy-26+k*26}" x2="{cx+26}" y2="{cy-26+k*26}" stroke="{BLK}" stroke-width="6" opacity="0.4" stroke-linecap="round"/>'
    return grp(cx, cy, s, g, rot=rot)


def d0(t, T):
    out = head(t, "60歳で給料が下がったら", 78, "雇用保険から最大10%", 90)
    t0 = 0.3 * T
    g, p = gauge(t, t0, 0.6)
    out += g
    val = int(round(100 - 40 * p))
    out += txt(330, 900, f"給料{val}%", 84, BLK)
    q = pop(t, t0 + 1.2)
    if q > 0:
        out += f'<rect x="624" y="594" width="{50*min(q,1):.1f}" height="122" rx="8" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
    out += grp(770, 875, q * (1 + 0.03 * math.sin(t * 8)), stamp(770, 875, "＋10%", 110, 400), rot=-4)
    return out


def d1(t, T):
    out = head(t, "もらえる条件は", 96, "この3つ", 130)
    out += row(t, 0.1 * T, 605, "60歳以上65歳未満")
    out += row(t, 0.28 * T, 755, "雇用保険に5年以上")
    out += row(t, 0.6 * T, 905, "給料が75%未満に下がった", hi=True)
    return out


def d2(t, T):
    out = head(t, "月30万円が18万円に", 92, "毎月18,000円プラス", 92, tb=0.5 * T)
    out += grp(300, 575, pop(t, 0.1, 0.3), txt(130, 592, "60歳のとき 30万円", 50, BLK, "start"))
    out += hbar(130, 612, 660 * prog(t, 0.2, 0.6), BLU, 84)
    t1 = 0.3 * T
    out += grp(300, 745, pop(t, t1, 0.3), txt(130, 762, "いま 18万円", 50, BLK, "start"))
    out += hbar(130, 782, 396 * prog(t, t1 + 0.1, 0.6), BLU, 84)
    t2 = 0.55 * T
    out += hbar(526, 782, 40 * prog(t, t2, 0.3), PNK, 84)
    for k in range(3):
        ph = (t * 1.2 + k / 3) % 1
        if t > t2:
            out += coin(546 + 40 * math.sin(k * 2.1), 700 + 60 * ph, 20) if ph < 0.85 else ""
    out += grp(560, 935, pop(t, t2 + 0.3) * (1 + 0.03 * math.sin(t * 8)), stamp(560, 935, "毎月＋18,000円", 72, 640), rot=-2)
    return out


def d3(t, T):
    out = head(t, "下がり方が小さいと", 88, "もらえる率も小さい", 92)
    items = [("60%", "に下がると", "10%", PNK, 96), ("70%", "に下がると", "4.16%", PNK, 70), ("75%以上", "なら", "なし", GRY, 90)]
    for k, (a, b, r, col, rs) in enumerate(items):
        x, t0 = 100 + k * 300, (0.05, 0.25, 0.6)[k] * T
        cx = x + 140
        inner = (card(x, 550, 280, 400) + txt(cx, 640, a, 64 if k < 2 else 50) + txt(cx, 694, b, 36)
                 + f'<polygon points="{cx-24},{722+5*math.sin(t*8+k):.1f} {cx+24},{722+5*math.sin(t*8+k):.1f} {cx},{752+5*math.sin(t*8+k):.1f}" fill="{BLK}"/>')
        inner += grp(cx, 850, pop(t, t0 + 0.4, 0.3) * (1 + 0.04 * math.sin(t * 8 + k)), txt(cx, 850 + rs * 0.36, r, rs, col))
        out += grp(cx, 750, pop(t, t0), inner)
    return out


def d4(t, T):
    out = head(t, "ただし もらえるのは", 86, "65歳になる月まで", 104)
    xs = [150 + k * 156 for k in range(6)]
    out += f'<line x1="150" y1="690" x2="930" y2="690" stroke="{BLK}" stroke-width="14" stroke-linecap="round"/>'
    p = clamp((t - 0.08 * T) / (0.35 * T))
    xp = 150 + 780 * p
    out += f'<line x1="150" y1="690" x2="{xp:.1f}" y2="690" stroke="{GLD}" stroke-width="26" stroke-linecap="round"/>'
    for k, x in enumerate(xs):
        out += f'<line x1="{x}" y1="664" x2="{x}" y2="716" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
        out += txt(x, 778, f"{60+k}" + ("歳" if k in (0, 5) else ""), 46, PNK if k == 5 else BLK)
    out += coin(xp, 690, 40)
    out += grp(770, 590, pop(t, 0.08 * T + 0.35 * T), pill(770, 590, "ここまで", 44, 260, PNK))
    box = card(130, 815, 820, 175, icon("old", 160, 830) + txt(330, 925, "年金の一部が止まることも", 46, BLK, "start"))
    out += grp(540, 900, pop(t, 0.55 * T), box)
    return out


def d5(t, T):
    out = head(t, "手続きは会社を通して", 84, "ハローワークへ", 120)
    out += grp(250, 720, pop(t, 0.15), building(130, 620, BLU, "会社"))
    out += grp(830, 720, pop(t, 0.3), building(710, 620, GRN, "ハローワーク"))
    if t > 0.5:
        ph = ((t - 0.5) * 0.9) % 1
        out += sheet(400 + 280 * ph, 730 - 70 * math.sin(math.pi * ph), rot=20 * math.sin(ph * 6), s=min(1, 4 * ph, 4 * (1 - ph)))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["60歳で給料が下がった人。", "条件に合えば、雇用保険から最大10パーセント。"], cap="高年齢雇用継続給付",
         note="※令和7年4月以降に要件を満たした人の率", draw=d0, sfx=[(0.0, "whoosh"), ("f0.3", "drop"), ("f0.3+1.2", "ding")]),
    dict(narr=["60歳から64歳で、雇用保険に5年以上。", "給料が60歳のときの75パーセント未満。"], cap="もらえる3つの条件", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.28", "pop"), ("f0.6", "pop"), ("f0.6+0.4", "ding")]),
    dict(narr=["月30万円が18万円に下がると、", "毎月1万8千円がプラス。"], cap="18万円の10%がプラス", note="※厚生労働省のパンフレットの例", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), ("f0.3", "tick"), ("f0.55", "pop"), ("f0.55+0.3", "ding")]),
    dict(narr=["下がり方が小さいと率も小さい。", "75パーセント以上なら、ゼロ。"], cap="下がり幅で率が変わる", note="※率は下がったあとの給料に対する割合", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.05", "pop"), ("f0.25", "pop"), ("f0.6", "pop"), ("f0.6+0.4", "drop")]),
    dict(narr=["もらえるのは65歳になる月まで。", "年金の一部が止まることも。"], cap="65歳まで・年金と調整", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.08", "swish"), ("f0.43", "ding"), ("f0.55", "pop")]),
    dict(narr=["手続きは会社を通してハローワークへ。", "フォローして、もらい忘れをふせごう。"], cap="フォローしてチェック", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v103_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v103_konenrei.mp4")
