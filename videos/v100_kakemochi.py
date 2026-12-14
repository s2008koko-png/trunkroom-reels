"""#100 掛け持ち（2か所以上から給与）の源泉徴収 — 「給与所得者の扶養控除等申告書」を提出している勤め先の給与が
主たる給与（税額表の甲欄）、それ以外の勤め先の給与が従たる給与（乙欄）。
令和8年分 月額表：社会保険料等控除後の給与等が月105,000円未満のとき、甲欄（扶養親族等0人）の税額は0円、
乙欄は「その金額の3.063%に相当する金額」。例：月80,000円 → 甲0円／乙 80,000×3.063%＝2,450円（1円未満切捨て）。
従たる給与は原則として年末調整できないので、確定申告で精算する。
（年末調整されなかった給与の収入金額と給与・退職以外の所得の合計が20万円以下の人などは申告不要の場合あり）
［令和8年4月1日現在法令等］
Sources (fetched 2026-12-14):
国税庁 No.2520 2か所以上から給与をもらっている人の源泉徴収
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2520.htm
国税庁 No.2511 税額表の種類と使い方
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2511.htm
国税庁 給与所得の源泉徴収税額表（令和8年分）月額表
  https://www.nta.go.jp/publication/pamph/gensen/zeigakuhyo2026/data/01-07.pdf
国税庁 月額表の乙欄を適用する給与等に対する税額の電算機計算について（令和8年分）
  https://www.nta.go.jp/publication/pamph/gensen/zeigakuhyo2026/data/denshi_02.pdf
国税庁 No.1900 給与所得者で確定申告が必要な人
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1900.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

BRN = "#C98B4B"


def envelope(cx, cy, lab, s=1.0, rot=0.0):
    """Pay envelope 280x190 centred at (cx, cy)."""
    g = (f'<rect x="{cx-140}" y="{cy-95}" width="280" height="190" rx="14" fill="{BRN}" stroke="{BLK}" stroke-width="8"/>'
         f'<polygon points="{cx-140},{cy-95} {cx},{cy-10} {cx+140},{cy-95}" fill="#B37636" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         + txt(cx, cy + 70, lab, 48, WHT))
    return grp(cx, cy, s, g, rot=rot)


def shop(x, y, lab, col):
    """Shop 240 wide, 226 tall, striped awning."""
    g = f'<rect x="{x}" y="{y+70}" width="240" height="156" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(4):
        g += f'<rect x="{x-10+k*65}" y="{y}" width="65" height="74" fill="{col if k % 2 == 0 else WHT}" stroke="{BLK}" stroke-width="6"/>'
    g += f'<rect x="{x+30}" y="{y+120}" width="70" height="106" fill="{BLK}"/><rect x="{x+130}" y="{y+120}" width="80" height="60" fill="{col}" opacity="0.5" stroke="{BLK}" stroke-width="5"/>'
    return g + pill(x + 120, y - 44, lab, 40, 160)


def paper(x, y, title, w=280, h=330):
    g = card(x, y, w, h) + txt(x + w / 2, y + 72, title, 40, BLK)
    for k in range(4):
        g += f'<line x1="{x+36}" y1="{y+124+k*48}" x2="{x+w-36-(60 if k == 3 else 0)}" y2="{y+124+k*48}" stroke="{BLK}" stroke-width="8" opacity="0.35" stroke-linecap="round"/>'
    return g


def stamp(cx, cy, text, size=76, w=440, col=PNK):
    h = size * 1.7
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="16" fill="{WHT}" stroke="{col}" stroke-width="12"/>'
            + txt(cx, cy + size * 0.36, text, size, col))


def cross(cx, cy, r=50):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>')


def ring(cx, cy, r=50):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="22"/>'


def d0(t, T):
    out = head(t, "同じ月8万円のバイト代", 78, "税金 0円と2,450円", 100)
    for k, (cx, lab, col, tt) in enumerate(((300, "0円", GRN, 0.35 * T), (780, "2,450円", PNK, 0.6 * T))):
        out += envelope(cx, 680 - 10 * abs(math.sin(t * 5 + k * 1.3)), "月8万円", pop(t, 0.15 + k * 0.15), rot=-4 + 8 * k)
        out += grp(cx, 900, pop(t, tt) * (1 + 0.03 * math.sin(t * 8 + k)), stamp(cx, 900, lab, 84, 380, col), rot=4 - 8 * k)
    out += grp(540, 680, pop(t, 0.3, 0.3), txt(540, 705, "vs", 70, BLK))
    return out


def d1(t, T):
    out = head(t, "ちがいは書類1枚", 100, "出せるのは1か所だけ", 92)
    out += grp(250, 760, pop(t, 0.15), shop(130, 660, "A店", BLU))
    out += grp(830, 760, pop(t, 0.25), shop(710, 660, "B店", RED))
    tm = 0.3 * T
    p = prog(t, tm, 1.0)
    cx = 540 - 290 * p
    cy = 760 - 90 * math.sin(math.pi * p)
    out += grp(cx, cy, pop(t, 0.3) * (0.62 - 0.3 * p), paper(cx - 140, cy - 165, "申告書"), rot=-10 * p)
    out += grp(250, 950, pop(t, tm + 0.9), pill(250, 950, "提出", 50, 220, GRN))
    tx = 0.68 * T
    out += grp(830, 800, pop(t, tx), cross(830, 800, 60))
    out += grp(830, 950, pop(t, tx + 0.15), pill(830, 950, "出せない", 46, 260, PNK))
    return out


def d2(t, T):
    out = head(t, "出していない勤め先は", 84, "多めに引かれる", 116)
    rows = [("申告書を出したA店", 8, GRN, "0円", 0.1 * T), ("出していないB店", 500, PNK, "3.063%", 0.4 * T)]
    for k, (lab, w, col, val, t0) in enumerate(rows):
        y = 560 + k * 200
        out += grp(350, y + 20, pop(t, t0, 0.3), txt(130, y + 40, lab, 50, BLK, "start"))
        ww = w * prog(t, t0 + 0.15, 0.8)
        out += hbar(130, y + 66, ww, col, 80)
        out += grp(130 + w + 110, y + 106, pop(t, t0 + 0.8, 0.3), txt(130 + w + 26, y + 130, val, 68, BLK, "start"))
    out += grp(540, 955, pop(t, 0.4 * T + 1.0), pill(540, 955, "月8万円なら 2,450円", 46, 560))
    return out


def d3(t, T):
    out = head(t, "でもこれは仮の計算", 92, "2か所目は年末調整なし", 84)
    for k, (x, lab, col) in enumerate(((130, "A店", BLU), (570, "B店", RED))):
        inner = pill(x + 190, 610, lab, 44, 180, col) + txt(x + 190, 720, "年末調整", 56, BLK)
        out += grp(x + 190, 760, pop(t, 0.15 + k * 0.15), card(x, 560, 380, 420, inner))
        # month dots filling Jan..Dec
        n = int(clamp((t - 0.5) / (0.45 * T)) * 12)
        for m in range(12):
            cxm, cym = x + 52 + (m % 6) * 55, 770 + (m // 6) * 50
            out += grp(cxm, cym, pop(t, 0.3 + k * 0.15, 0.2), f'<circle cx="{cxm}" cy="{cym}" r="18" fill="{GLD if m < n else WHT}" stroke="{BLK}" stroke-width="5"/>')
        tmk = 0.5 + 0.45 * T + 0.1 + k * 0.25
        out += grp(x + 190, 910, pop(t, tmk), ring(x + 190, 910, 40) if k == 0 else cross(x + 190, 910, 40))
    return out


def d4(t, T):
    out = head(t, "だから確定申告で", 92, "1年分をまとめて精算", 92)
    out += grp(540, 740, pop(t, 0.15), card(340, 660, 400, 160, txt(540, 765, "確定申告", 76, BLK)))
    tm = 0.2 * T
    for k, sx in enumerate((180, 900)):
        p = prog(t, tm + k * 0.25, 0.9)
        ex = 420 + 240 * k
        cx = sx + (ex - sx) * p
        cy = 720 - 135 * p - 60 * math.sin(math.pi * p)
        out += envelope(cx, cy, "A店" if k == 0 else "B店", pop(t, 0.2 + k * 0.1) * (0.6 - 0.25 * p), rot=(-8 + 16 * k) * (1 - 0.5 * p))
    tr = 0.6 * T
    out += grp(300, 910, pop(t, tr) * (1 + 0.03 * math.sin(t * 8)), pill(300, 910, "払いすぎは戻る", 44, 400, GRN))
    out += grp(780, 910, pop(t, tr + 0.5) * (1 + 0.03 * math.sin(t * 8 + 1)), pill(780, 910, "不足は納める", 44, 400, PNK))
    return out


def d5(t, T):
    out = head(t, "掛け持ちの税金は", 92, "最後に精算される", 108)
    out += envelope(300, 680 - 16 * abs(math.sin(t * 6)), "A店", 0.8 * pop(t, 0.2), rot=-6)
    out += envelope(780, 680 - 16 * abs(math.sin(t * 6 + 1.2)), "B店", 0.8 * pop(t, 0.35), rot=6)
    out += grp(540, 680, pop(t, 0.5), txt(540, 710, "＋", 90, BLK))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["同じ月8万円のバイト代でも、所得税が、0円のところと、2450円のところがあります。"], cap="同じ給料で差が出る",
         note="※令和8年分 月額表・社保控除後8万円の例", draw=d0, sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.35", "tick"), ("f0.6", "ding")]),
    dict(narr=["ちがいは、扶養控除等申告書という書類。", "出せるのは、1か所だけです。"], cap="申告書は1か所だけ", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.25, "pop"), ("f0.3", "swish"), ("f0.3+0.9", "ding"), ("f0.68", "drop")]),
    dict(narr=["出していない勤め先では、所得税が多めに引かれます。"], cap="多めに引かれる計算", note="※令和8年分 月額表・月105,000円未満の場合", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.4", "tick"), ("f0.4+0.8", "chomp")]),
    dict(narr=["でも、これは仮の計算。", "2か所目の給料は、年末調整されません。"], cap="2か所目は年末調整なし", note="※従たる給与は原則 年末調整の対象外", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.45+0.6", "ding"), ("f0.45+0.85", "drop")]),
    dict(narr=["だから、確定申告でまとめて精算。", "払いすぎは戻り、不足は納めます。"], cap="確定申告でまとめて精算", note="※申告が不要な場合もあります", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.2", "swish"), ("f0.6", "ding"), ("f0.6+0.5", "tick")]),
    dict(narr=["かけもちの税金は、最後に精算されます。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v100_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v100_kakemochi.mp4")
