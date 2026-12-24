"""#129 税金の払い方（国税の納付方法）
国税庁「税金の納付」：納付方法は ①振替納税 ②ダイレクト納付(e-Taxによる口座振替) ③インターネットバンキング等 ④クレジットカード納付
⑤スマホアプリ納付 ⑥コンビニ納付(QRコード) ⑦金融機関または所轄税務署の窓口で現金納付 の7つ。
振替納税：届け出た預貯金口座から自動で引き落とし（申告所得税・個人事業者の消費税）。
スマホアプリ納付：納付額30万円以下・決済手数料は発生しない・アカウント残高での支払いのみ・領収書は出ない。
クレジットカード納付：1,000万円未満・決済手数料がかかる（1円〜10,000円は99円〈税込〉、以降10,000円をこえるごとに加算）・手数料は国の収入ではない。
コンビニ納付(QRコード)：30万円以下・QRコードを自分で作成して現金で納付。
Sources (fetched 2026-12-24 JST):
国税庁 【税金の納付】 https://www.nta.go.jp/taxes/shiraberu/shinkoku/qa/10.htm
国税庁 スマホアプリ納付の手続 https://www.nta.go.jp/taxes/nozei/nofu/smartphone_nofu/index.htm
国税庁 クレジットカード納付のQ&A https://www.nta.go.jp/taxes/tetsuzuki/shinsei/nofu-shomei/nofu/credit_nofu/credit_qa.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"


def office(cx, cy, s=1.0, label="税", col=RED):
    """Small public office with a round sign."""
    g = (f'<rect x="{cx-80}" y="{cy-40}" width="160" height="130" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
         f'<rect x="{cx-95}" y="{cy-66}" width="190" height="30" rx="6" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
         f'<rect x="{cx-18}" y="{cy+34}" width="36" height="56" fill="{BLK}"/>'
         f'<rect x="{cx-62}" y="{cy-16}" width="32" height="32" fill="{BLU}" stroke="{BLK}" stroke-width="5"/>'
         f'<rect x="{cx+30}" y="{cy-16}" width="32" height="32" fill="{BLU}" stroke="{BLK}" stroke-width="5"/>'
         f'<circle cx="{cx}" cy="{cy-104}" r="38" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>' + txt(cx, cy - 88, label, 44, col))
    return grp(cx, cy, s, g)


def bank(cx, cy, s=1.0):
    g = (f'<polygon points="{cx-100},{cy-40} {cx},{cy-110} {cx+100},{cy-40}" fill="{GLD}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="{cx-95}" y="{cy+70}" width="190" height="24" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>')
    for dx in (-66, -22, 22, 66):
        g += f'<rect x="{cx+dx-12}" y="{cy-36}" width="24" height="104" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
    g += txt(cx, cy - 52, "¥", 40, BLK)
    return grp(cx, cy, s, g)


def phone(cx, cy, t=0.0, s=1.0):
    g = (f'<rect x="{cx-95}" y="{cy-170}" width="190" height="340" rx="28" fill="{BLK}"/>'
         f'<rect x="{cx-80}" y="{cy-140}" width="160" height="270" rx="10" fill="{WHT}"/>'
         f'<circle cx="{cx}" cy="{cy+150}" r="10" fill="{WHT}"/>'
         + txt(cx, cy - 78, "残高", 40, BLK)
         + f'<rect x="{cx-58}" y="{cy-40}" width="116" height="116" rx="24" fill="{PNK}"/>' + txt(cx, cy + 42, "¥", 84, WHT))
    return grp(cx, cy, s, g, rot=4 * math.sin(t * 3))


def ccard(cx, cy, s=1.0, rot=-8.0):
    g = (f'<rect x="{cx-190}" y="{cy-120}" width="380" height="240" rx="24" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-190}" y="{cy-78}" width="380" height="44" fill="{BLK}"/>'
         f'<rect x="{cx-150}" y="{cy-6}" width="70" height="52" rx="8" fill="{GLD}" stroke="{BLK}" stroke-width="5"/>')
    for k in range(4):
        g += f'<rect x="{cx-150+k*78}" y="{cy+70}" width="60" height="16" rx="6" fill="{WHT}"/>'
    return grp(cx, cy, s, g, rot=rot)


def qr(cx, cy, s=1.0):
    """A QR-like checker (a drawing, not a working code)."""
    n, c = 9, 22
    x0, y0 = cx - n * c / 2, cy - n * c / 2
    g = f'<rect x="{x0-16}" y="{y0-16}" width="{n*c+32}" height="{n*c+32}" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    pat = ["111010111", "101001101", "111010111", "000110000", "101101011", "010010100", "111001011", "101010010", "111011101"]
    for r, row in enumerate(pat):
        for k, ch in enumerate(row):
            if ch == "1":
                g += f'<rect x="{x0+k*c}" y="{y0+r*c}" width="{c}" height="{c}" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def shop(cx, cy, t=0.0, s=1.0):
    g = f'<rect x="{cx-150}" y="{cy-50}" width="300" height="170" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(6):
        g += f'<rect x="{cx-156+k*52}" y="{cy-104}" width="52" height="56" fill="{GRN if k % 2 == 0 else WHT}" stroke="{BLK}" stroke-width="6"/>'
    g += (f'<rect x="{cx-120}" y="{cy-20}" width="110" height="90" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>'
          f'<rect x="{cx+30}" y="{cy-10}" width="80" height="130" fill="{BLK}"/>'
          f'<circle cx="{cx+46}" cy="{cy+60}" r="6" fill="{WHT}"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "確定申告のあとの税金", 76, "払い方は7つある", 104)
    names = ["口座振替", "ダイレクト", "ネットバンク", "クレカ", "スマホ", "コンビニ", "窓口"]
    n = 0
    for k, nm in enumerate(names):
        cx = 202 + (k % 4) * 225 if k < 4 else 315 + (k - 4) * 225
        cy = 600 if k < 4 else 700
        t0 = 0.3 + k * 0.32
        if t >= t0:
            n = k + 1
        out += grp(cx, cy, pop(t, t0, 0.3), pill(cx, cy, nm, 32, 212, PNK if k in (0, 4, 3, 5) else BLK))
    bump = 1 + 0.12 * max(0, 1 - abs((t - 0.3) % 0.32) / 0.12) if 0 < n < 7 else 1
    out += grp(540, 880, bump, txt(430, 950, "ぜんぶで", 60, BLK) + txt(700, 965, "7つ", 190, PNK))
    return out


def d1(t, T):
    out = head(t, "口座から自動で", 80, "振替納税", 130)
    out += bank(230, 760, 1.25 * pop(t, 0.15)) + office(850, 770, 1.25 * pop(t, 0.3))
    t1 = 0.3 * T
    if t > t1:
        out += f'<line x1="370" y1="800" x2="720" y2="800" stroke="{BLK}" stroke-width="8" stroke-dasharray="20 16" stroke-dashoffset="{-(t*120) % 36:.1f}"/>'
        for k in range(3):
            ph = ((t - t1) * 0.55 + k / 3) % 1
            out += coin(380 + 330 * ph, 760 - 40 * math.sin(ph * math.pi), 30)
    out += grp(540, 610, pop(t, t1 + 0.2), pill(540, 610, "自動", 54, 220, PNK))
    out += grp(540, 958, pop(t, 0.12 * T), pill(540, 958, "口座を届けておく", 44, 480))
    return out


def d2(t, T):
    out = head(t, "スマホ決済アプリ", 80, "30万円以下 手数料なし", 80)
    out += phone(260, 760, t, pop(t, 0.2)) + office(850, 790, 1.15 * pop(t, 0.35))
    t1 = 0.25 * T
    for k in range(3):
        ph = ((t - t1) * 0.6 + k / 3) % 1
        if t > t1:
            out += coin(390 + 340 * ph, 800 - 90 * math.sin(ph * math.pi), 28)
    t2 = 0.5 * T
    out += grp(600, 600, pop(t, t2), pill(600, 600, "30万円以下", 46, 330, PNK))
    out += grp(640, 950, pop(t, t2 + 0.5), pill(640, 950, "手数料 0円", 46, 330))
    return out


def d3(t, T):
    out = head(t, "クレジットカード", 80, "決済手数料がかかる", 96)
    out += ccard(310, 700 + 8 * math.sin(t * 3), pop(t, 0.2))
    t1 = 0.45 * T
    # tax block + extra fee block growing on top
    out += grp(790, 800, pop(t, 0.4), f'<rect x="680" y="700" width="220" height="230" rx="14" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>' + txt(790, 838, "税金", 64))
    h = 70 * prog(t, t1, 0.5)
    if h > 1:
        out += f'<rect x="680" y="{692-h:.1f}" width="220" height="{h:.1f}" rx="12" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
    out += grp(790, 655, pop(t, t1 + 0.4), txt(790, 672, "＋手数料", 40, WHT))
    out += grp(540, 580, pop(t, t1 + 0.6) * (1 + 0.04 * math.sin(t * 9)), txt(790, 592, "↑上のせ", 44, PNK))
    out += grp(330, 940, pop(t, 0.15 * T), pill(330, 940, "1,000万円未満", 42, 380))
    return out


def d4(t, T):
    out = head(t, "コンビニで現金", 80, "30万円以下", 130)
    out += shop(300, 760, t, 1.2 * pop(t, 0.2))
    t1 = 0.45 * T
    out += grp(770, 730, pop(t, t1), qr(770, 730))
    # scanning line over the code
    if t > t1 + 0.4:
        sy = 730 + 95 * math.sin((t - t1) * 3.5)
        out += f'<rect x="650" y="{sy-5:.1f}" width="240" height="10" rx="5" fill="{PNK}"/>'
    out += grp(770, 910, pop(t, t1 + 0.3), pill(770, 910, "自分で作る", 44, 320, PNK))
    out += grp(300, 960, pop(t, 0.3), coin(300, 950, 34))
    return out


def d5(t, T):
    out = head(t, "払い方は", 80, "申告の前に決めよう", 96)
    out += grp(250, 700, pop(t, 0.2), phone(250, 700 - 16 * abs(math.sin(t * 5)), t, 0.6))
    out += ccard(540, 700 - 16 * abs(math.sin(t * 5 + 1)), 0.6 * pop(t, 0.35))
    out += bank(830, 710 - 16 * abs(math.sin(t * 5 + 2)), 1.0 * pop(t, 0.5))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["確定申告のあとの税金、払い方は7つあります。", "現金だけじゃない。"], cap="税金の払い方は7つ", note="※国税庁「税金の納付」より", draw=d0,
         sfx=[(0.0, "whoosh")] + [(0.3 + k * 0.32, "tick") for k in range(7)] + [(2.6, "ding")]),
    dict(narr=["口座を届けておけば、自動で引き落とし。", "振替納税といいます。"], cap="口座から自動で引き落とし", csize=58, draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.3+0.2", "ding")]),
    dict(narr=["スマホの決済アプリでも払えます。", "30万円以下なら使えて、手数料はなし。"], cap="30万円以下 手数料なし", note="※アプリの残高から支払う", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.5", "pop"), ("f0.5+0.5", "ding")]),
    dict(narr=["クレジットカードも使えます。", "ただし、決済手数料がかかります。"], cap="カードは手数料がかかる", csize=58, note="※1万円ごとに99円(税込)が目安", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "drop")]),
    dict(narr=["コンビニで現金払いもできます。", "30万円以下で、QRコードを自分で作ります。"], cap="QRコードを作って持参", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "pop"), ("f0.45+0.4", "tick")]),
    dict(narr=["払い方は、申告の前に決めておこう。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v129_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v129_nofuhoho.mp4")
