"""#061 付加年金 — 月400円を足すと 年金が「200円×納めた月数」ふえる（国民年金 第1号被保険者など）.
Sources (fetched 2026-12-01):
  日本年金機構 付加保険料の納付 https://www.nenkin.go.jp/service/kokunen/hokenryo/fukanofu.html
  日本年金機構 用語集 付加年金 https://www.nenkin.go.jp/service/yougo/hagyo/fukanenkin.html
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def mark(cx, cy, ok, r=44):
    if ok:
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="16"/>'
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>')


def d0(t, T):
    out = head(t, "月400円 足すだけで", 80, "年金が上乗せ", 120)
    out += txt(130, 760, "老後の年金", 44, BLK, "start")
    out += hbar(130, 780, 560, BLK, 110)
    p = prog(t, 0.45 * T, 0.8)
    out += hbar(690, 780, 250 * p, PNK, 110)
    out += grp(815, 730, pop(t, 0.45 * T + 0.6), pill(815, 730, "＋付加年金", 40, 270, PNK))
    for k in range(3):
        q = clamp((t - 0.3 - k * 0.45) / 0.5)
        if 0 < q < 1:
            out += coin(815, 560 + 200 * q * q, 40)
    return out + grp(330, 610, pop(t, 0.2), pill(330, 610, "毎月 400円", 52, 400))


def d1(t, T):
    out = head(t, "ふえる年金（年額）は", 76, "200円×納めた月数", 88)
    m = max(1, min(12, int(1 + 11 * clamp((t - 0.5) / (0.6 * T)))))
    out += grp(290, 700, pop(t, 0.2), card(110, 570, 360, 270, txt(290, 650, "納めた月数", 44) + txt(290, 790, f"{m}か月", 110, BLK)))
    out += grp(540, 700, pop(t, 0.4), txt(540, 735, "→", 90, PNK))
    out += grp(790, 700, pop(t, 0.5), card(610, 570, 360, 270, txt(790, 650, "年金 ＋", 44) + txt(790, 780, f"{200*m:,}円", 74, PNK)))
    for k in range(m):
        out += coin(150 + k * 70, 930, 30)
    return out


def d2(t, T):
    out = head(t, "40年 納めた場合", 80, "年96,000円ふえる", 96)
    p = prog(t, 0.3, 0.6 * T)
    out += grp(540, 660, pop(t, 0.2), txt(540, 715, f"＋{int(round(96000*p/1000)*1000):,}円", 146, PNK if p >= 1 else BLK))
    out += txt(130, 845, "老後の年金（1年分）", 40, BLK, "start")
    out += hbar(130, 865, 600, BLK, 90) + hbar(730, 865, 210 * p, PNK, 90)
    return out


def d3(t, T):
    out = head(t, "2年以上 受け取ると", 80, "納めた額以上に", 110)
    rows = [("納めた合計", 19.2, BLK, "19.2万円", 0.2), ("受け取り 1年", 9.6, PNK, "9.6万円", 0.3 * T), ("受け取り 2年", 19.2, PNK, "19.2万円", 0.5 * T), ("受け取り 3年", 28.8, PNK, "28.8万円", 0.7 * T)]
    for k, (lab, v, col, val, t0) in enumerate(rows):
        y = 545 + k * 112
        out += grp(250, y + 60, pop(t, t0, 0.3), txt(110, y + 76, lab, 40, BLK, "start"))
        w = v * 15
        out += hbar(380, y + 30, w * prog(t, t0 + 0.1, 0.5), col, 62)
        out += grp(380 + w + 90, y + 60, pop(t, t0 + 0.5, 0.3), txt(380 + w + 18, y + 78, val, 44, BLK, "start"))
    return out


def d4(t, T):
    out = head(t, "ただし だれでもは", 80, "入れない", 130)
    rows = [(True, "国民年金 第1号の人など"), (False, "国民年金基金と同時"), (False, "物価に合わせた増額")]
    for k, (ok, lab) in enumerate(rows):
        y = 545 + k * 150
        t0 = 0.15 * T + k * 0.28 * T
        out += grp(540, y + 65, pop(t, t0), card(110, y, 860, 130, mark(195, y + 65, ok, 34) + txt(280, y + 84, lab, 52, BLK, "start")))
    return out


def d5(t, T):
    out = head(t, "申し込みは", 80, "役所か年金事務所", 100)
    for k, (lab, x) in enumerate((("市区町村の役所", 100), ("年金事務所", 560))):
        out += grp(x + 210, 690, pop(t, 0.25 + k * 0.3), card(x, 560, 420, 260, icon("school" if k == 0 else "old", x + 145, 580) + txt(x + 210, 785, lab, 46)))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["国民年金に月400円を足すと、年金がふえます。", "ふか年金です。"], cap="付加年金という制度", draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), (0.75, "tick"), (1.2, "tick"), ("f0.45+0.6", "ding")]),
    dict(narr=["ふえる年金は、1年で、200円かける納めたつきすう。"], cap="200円×納めた月数", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.5, "pop")] + [(f"f{0.1*k+0.1:.2f}", "tick") for k in range(1, 6)]),
    dict(narr=["40年納めると、年金が毎年、9万6千円ふえます。"], cap="毎年 9万6千円の上乗せ", note="※20歳から60歳まで480月納めた例", draw=d2,
         sfx=[(0.0, "whoosh"), (0.3, "drop"), ("f0.6+0.3", "ding")]),
    dict(narr=["納めた合計は19万2千円。", "2年以上受け取ると、納めた額以上に。"], cap="2年で納めた額と同じ", note="※40年納めた例 400円×480月＝19.2万円", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), ("f0.3", "tick"), ("f0.5", "ding"), ("f0.7", "tick")]),
    dict(narr=["ただし、対象は国民年金の第1号の人など。", "物価に合わせた増額はありません。"], cap="入れる人に条件がある", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.15", "pop"), ("f0.43", "pop"), ("f0.71", "pop")]),
    dict(narr=["申し込みは、役所か年金事務所。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), (0.55, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v061_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v061_fuka.mp4")
