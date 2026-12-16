"""#106 特定支出控除（会社員の「経費」） — 給与所得者が特定支出をし、その年の合計額が
給与所得控除額の2分の1をこえるとき、こえた部分を給与所得控除後の所得金額から差し引ける。確定申告が必要。
特定支出は7種類：通勤費／職務上の旅費／転居費（転勤）／研修費／資格取得費／帰宅旅費（単身赴任など）／
勤務必要経費（図書費・衣服費・交際費等、合計65万円まで）。
職務に直接必要であることについて給与の支払者の証明が必要（研修費・資格取得費のうち教育訓練の部分は
キャリアコンサルタントの証明も可）。会社からの補てんで非課税の部分、教育訓練給付金などの部分は対象外。
給与所得控除（令和8年分・9年分）：収入360万円超660万円以下は 収入×20%＋44万円 → 500万円なら144万円、半分は72万円。
例：特定支出100万円 → 100−72＝28万円を引ける。
Sources (fetched 2026-12-16, 令和8年4月1日現在法令等):
国税庁 No.1415 給与所得者の特定支出控除
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1415.htm
国税庁 No.1410 給与所得控除
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1410.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

BRN = "#8B5A2B"


def case(cx, cy, s=1.0, rot=0.0):
    g = (f'<rect x="{cx-55}" y="{cy-128}" width="110" height="60" rx="16" fill="none" stroke="{BLK}" stroke-width="14"/>'
         f'<rect x="{cx-150}" y="{cy-90}" width="300" height="200" rx="24" fill="{BRN}" stroke="{BLK}" stroke-width="8"/>'
         f'<line x1="{cx-150}" y1="{cy-10}" x2="{cx+150}" y2="{cy-10}" stroke="{BLK}" stroke-width="7"/>'
         f'<rect x="{cx-26}" y="{cy-32}" width="52" height="44" rx="8" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>')
    return grp(cx, cy, s, g, rot=rot)


def receipt(cx, cy, s=1.0, rot=0.0):
    g = (f'<path d="M{cx-42} {cy-60} L{cx+42} {cy-60} L{cx+42} {cy+52} L{cx+21} {cy+64} L{cx} {cy+52} L{cx-21} {cy+64} L{cx-42} {cy+52} Z" fill="{WHT}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
         + txt(cx, cy - 22, "¥", 34, PNK))
    for k in range(2):
        g += f'<line x1="{cx-24}" y1="{cy+4+k*22}" x2="{cx+24-(14 if k else 0)}" y2="{cy+4+k*22}" stroke="{BLK}" stroke-width="6" opacity="0.4" stroke-linecap="round"/>'
    return grp(cx, cy, s, g, rot=rot)


def sheet(cx, cy, s=1.0, rot=0.0):
    g = f'<rect x="{cx-80}" y="{cy-100}" width="160" height="200" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(4):
        g += f'<line x1="{cx-54}" y1="{cy-62+k*34}" x2="{cx+54-(34 if k == 3 else 0)}" y2="{cy-62+k*34}" stroke="{BLK}" stroke-width="7" opacity="0.4" stroke-linecap="round"/>'
    return grp(cx, cy, s, g, rot=rot)


def d0(t, T):
    out = head(t, "会社員にも", 100, "経費が認められる", 104)
    out += case(540, 830, 1.0, rot=2 * math.sin(t * 5))
    for k in range(6):
        t0 = 0.15 * T + k * 0.32
        u = clamp((t - t0) / 0.7)
        if 0 < u < 1:
            sx = 130 if k % 2 == 0 else 950
            x = sx + (540 - sx) * u
            y = 600 + 40 * (k % 3) + (760 - 600) * u * u - 90 * math.sin(math.pi * u)
            out += receipt(x, y, 1 - 0.5 * u, rot=(-200 if k % 2 else 200) * u)
    out += grp(540, 600, pop(t, 0.55 * T) * (1 + 0.04 * math.sin(t * 8)), pill(540, 600, "特定支出控除", 64, 520, PNK))
    return out


def d1(t, T):
    out = head(t, "ふつうは自動で引かれる", 80, "給与所得控除", 130)
    x0, w, y = 140, 800, 700
    seg = w * 144 / 500
    out += grp(540, 610, pop(t, 0.15), txt(x0, 660, "給与収入 500万円", 54, BLK, "start"))
    out += grp(540, y + 50, pop(t, 0.15), hbar(x0, y, w, GLD, 100))
    t0 = 0.5 * T
    p = prog(t, t0, 0.7)
    if t > 0.25:
        out += f'<rect x="{x0+w-seg:.1f}" y="{y+p*135:.1f}" width="{seg:.1f}" height="100" rx="8" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>'
        if p > 0:
            out += f'<rect x="{x0+w-seg:.1f}" y="{y}" width="{seg:.1f}" height="100" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6" stroke-dasharray="14 10" opacity="{p:.2f}"/>'
        out += txt(x0 + w - seg / 2, y + 68 + p * 135, "144万円", 50, WHT)
    out += grp(380, 890, pop(t, t0 + 0.6) * (1 + 0.03 * math.sin(t * 8)), pill(380, 890, "式で自動的に引く", 46, 470, PNK))
    return out


def d2(t, T):
    out = head(t, "自腹が半分をこえたら", 84, "こえた分を引ける", 104)
    x0, u = 130, 4.0
    out += grp(300, 580, pop(t, 0.1), txt(x0, 594, "給与所得控除 144万円", 42, BLK, "start"))
    out += hbar(x0, 612, 144 * u * prog(t, 0.2, 0.6), BLU, 66)
    hx = x0 + 72 * u
    t1 = 0.28 * T
    q = prog(t, t1, 0.4)
    if q > 0:
        for ya, yb in ((604, 686), (768, 860)):
            out += f'<line x1="{hx}" y1="{ya}" x2="{hx}" y2="{ya+(yb-ya)*q:.1f}" stroke="{WHT}" stroke-width="8" stroke-dasharray="14 10"/>'
    out += grp(hx, 915, pop(t, t1 + 0.3), pill(hx, 915, "半分＝72万円", 44, 360))
    t2 = 0.45 * T
    out += grp(300, 745, pop(t, t2 - 0.2), txt(x0, 758, "仕事の自腹 100万円", 42, BLK, "start"))
    wv = 100 * u * prog(t, t2, 1.2)
    out += hbar(x0, 776, min(wv, 72 * u), BLK, 66)
    if wv > 72 * u:
        out += hbar(hx, 776, wv - 72 * u, PNK, 66)
    t3 = t2 + 1.3
    out += grp(770, 809, pop(t, t3) * (1 + 0.04 * math.sin(t * 8)), pill(770, 809, "こえた28万円", 48, 380, PNK))
    return out


def d3(t, T):
    out = head(t, "対象になる自腹は", 100, "7種類", 150)
    items = [("通勤費", 240, 610, 270), ("職務の旅費", 540, 610, 290), ("転居費", 840, 610, 270),
             ("研修費", 240, 735, 270), ("資格取得費", 540, 735, 290), ("帰宅旅費", 840, 735, 270)]
    step = 0.62 * T / 7
    for k, (lab, cx, cy, w) in enumerate(items):
        out += grp(cx, cy, pop(t, 0.2 + k * step), pill(cx, cy, lab, 46, w), rot=2 * math.sin(t * 4 + k))
    out += grp(540, 880, pop(t, 0.2 + 6 * step) * (1 + 0.02 * math.sin(t * 8)), pill(540, 880, "本・服・交際費（65万円まで）", 48, 800, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし条件あり", 100, "会社の証明が必要", 104, tb=0.3)
    a = txt(310, 632, "会社の証明", 54) + sheet(310, 770, rot=3 * math.sin(t * 4))
    t0 = 0.3 * T
    st = (f'<circle cx="360" cy="820" r="52" fill="none" stroke="{PNK}" stroke-width="10"/>' + txt(360, 836, "証明", 44, PNK))
    q = clamp((t - t0) / 0.25)
    a += grp(360, 820, (2.2 - 1.2 * q) if t > t0 else 0, st, rot=-14, op=q)
    a += txt(310, 935, "が必要", 48, PNK)
    out += grp(310, 765, pop(t, 0.1), card(100, 560, 420, 410, a))
    t1 = 0.58 * T
    cy = 770 - 12 * abs(math.sin(t * 5))
    b = txt(770, 632, "会社が出した分", 50) + coin(770, cy, 62)
    x = (f'<line x1="700" y1="700" x2="840" y2="840" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>'
         f'<line x1="840" y1="700" x2="700" y2="840" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>')
    b += grp(770, 770, pop(t, t1 + 0.4), x) + txt(770, 935, "は対象外", 48, PNK)
    out += grp(770, 765, pop(t, t1), card(560, 560, 420, 410, b))
    return out


def d5(t, T):
    out = head(t, "使うときは", 100, "確定申告で", 140)
    out += case(300, 720 - 16 * abs(math.sin(t * 6)), 0.75 * pop(t, 0.2))
    for k in range(3):
        cx = 560 + k * 140
        out += receipt(cx, 690 - 20 * abs(math.sin(t * 6 + 0.7 * (k + 1))), 1.1 * pop(t, 0.35 + k * 0.15), rot=8 * math.sin(t * 4 + k))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["会社員にも、経費が認められることがある。", "名前は、特定支出控除。"], cap="特定支出控除って何？", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.15", "swish"), ("f0.15+0.7", "tick"), ("f0.15+1.3", "tick"), ("f0.55", "ding")]),
    dict(narr=["ふつうは、給与所得控除が経費のかわり。", "年収500万円なら、144万円。"], cap="年収500万円で144万円",
         note="※令和8年分・給与収入500万円の場合", draw=d1, sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.5", "drop"), ("f0.5+0.6", "ding")]),
    dict(narr=["でも、仕事の自腹がその半分をこえたら、", "こえた分も、所得から引けます。"], cap="半分をこえた分を引く",
         note="※例：年収500万円・特定支出100万円", draw=d2, sfx=[(0.0, "whoosh"), ("f0.28", "tick"), ("f0.45", "swish"), ("f0.45+1.3", "ding")]),
    dict(narr=["対象は7種類。", "通勤、転勤の引っ越し、研修、資格など。"], cap="対象は7種類", draw=d3,
         sfx=[(0.0, "whoosh")] + [(f"f{0.62*k/7:.3f}+0.2", "pop") for k in range(7)]),
    dict(narr=["ただし、会社の証明が必要です。", "会社が出してくれた分は、対象外。"], cap="会社の証明が必要", note="※研修・資格は別の証明でよい場合あり", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.3", "drop"), ("f0.58", "pop"), ("f0.58+0.4", "tick")]),
    dict(narr=["使うときは、確定申告で。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v106_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v106_tokuteishishutsu.mp4")
