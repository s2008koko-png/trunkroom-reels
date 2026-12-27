"""#139 レシートの「Tから始まる13桁」＝インボイスの登録番号
・インボイス制度（適格請求書等保存方式）は令和5年（2023年）10月1日開始。
・インボイス＝売手が買手に対し、正確な適用税率や消費税額等を伝えるための手段（一定の事項が書かれた請求書・納品書・レシート等）。
・買手は、一定の事項を記載した帳簿及び請求書等（インボイス）の保存が仕入税額控除の要件。
・インボイスを交付できるのは、税務署長の登録を受けたインボイス発行事業者に限られる（登録は課税事業者のみ）。
・登録番号：法人番号がある事業者＝「T」＋法人番号（13桁）。それ以外（個人事業者など）＝「T」＋13桁の数字
  （マイナンバーは使わず、法人番号とも重複しない事業者ごとの番号）。
・国税庁の公表サイトで登録番号を入力すると、対応する情報（氏名又は名称）が表示される。
・画面の番号「T1234567890123」は見本（実在の番号ではない）。
Sources (fetched 2026-12-27 JST):
国税庁 公表サイト 登録番号とは https://www.invoice-kohyo.nta.go.jp/about-toroku/index.html
国税庁 公表サイト ご利用方法 https://www.invoice-kohyo.nta.go.jp/aboutweb/riyou_houhou.html
国税庁 リーフレット（インボイス制度の概要） https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/pdf/300416.pdf
国税庁 インボイス制度（応用編・令和8年5月） https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/pdf/0023011-048_03.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

NUM = "1234567890123"
GRY = "#E6E6E6"


def paper(x, y, w, h):
    zig = " ".join(f"L{x + w - k * 30:.0f} {y + h + (14 if k % 2 else 0):.0f}" for k in range(1, int(w / 30) + 1))
    return f'<path d="M{x} {y} L{x+w} {y} L{x+w} {y+h} {zig} Z" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'


def shop(x, y):
    g = f'<rect x="{x}" y="{y+70}" width="220" height="150" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(4):
        g += f'<rect x="{x-10+k*60}" y="{y}" width="60" height="74" fill="{PNK if k % 2 == 0 else WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<rect x="{x+30}" y="{y+120}" width="70" height="100" fill="{BLK}"/><rect x="{x+125}" y="{y+115}" width="65" height="55" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>'
    return g


def person(cx, cy, col):
    return (f'<path d="M{cx-70} {cy+120} L{cx-70} {cy+40} Q{cx-70} {cy-10} {cx} {cy-10} Q{cx+70} {cy-10} {cx+70} {cy+40} L{cx+70} {cy+120} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy-60}" r="48" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
            f'<circle cx="{cx-16}" cy="{cy-64}" r="6" fill="{BLK}"/><circle cx="{cx+16}" cy="{cy-64}" r="6" fill="{BLK}"/>')


def doc(cx, cy, s=1.0, rot=0.0):
    g = (f'<rect x="{cx-70}" y="{cy-90}" width="140" height="180" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         + pill(cx, cy - 46, "10%", 30, 110, RED) + pill(cx, cy + 14, "8%", 30, 110, GRN)
         + f'<line x1="{cx-48}" y1="{cy+62}" x2="{cx+48}" y2="{cy+62}" stroke="{BLK}" stroke-width="7"/>')
    return grp(cx, cy, s, g, rot=rot)


def glass(cx, cy, r=60):
    return (f'<line x1="{cx+r*0.7:.1f}" y1="{cy+r*0.7:.1f}" x2="{cx+r*1.55:.1f}" y2="{cy+r*1.55:.1f}" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{WHT}" fill-opacity="0.4" stroke="{BLK}" stroke-width="12"/>')


def d0(t, T):
    out = head(t, "レシートにある", 80, "Tから始まる13桁", 104)
    g = paper(300, 540, 480, 430)
    g += txt(540, 606, "レシート", 44, BLK)
    for k in range(3):
        g += f'<rect x="340" y="{640 + k * 56}" width="{250 - k * 40}" height="22" rx="6" fill="{GRY}"/><rect x="650" y="{640 + k * 56}" width="90" height="22" rx="6" fill="{GRY}"/>'
    n = int(clamp((t - 0.2 * T) / (0.45 * T)) * 13 + 0.001)
    pulse = 0.5 + 0.5 * abs(math.sin(t * 6))
    g += f'<rect x="322" y="842" width="436" height="92" rx="12" fill="{YEL}" stroke="{PNK}" stroke-width="{6 + 6 * pulse:.1f}"/>'
    g += txt(340, 908, "T", 62, PNK, "start") + txt(388, 904, NUM[:n], 42, BLK, "start")
    out += grp(540, 760, pop(t, 0.1), g)
    out += grp(170, 700, pop(t, 0.3) * (1 + 0.08 * math.sin(t * 7)), txt(170, 760, "？", 170, PNK))
    out += grp(900, 700, pop(t, 0.2 * T + 0.45 * T), pill(895, 700, "13桁", 52, 180, PNK))
    return out


def d1(t, T):
    out = head(t, "インボイスとは", 80, "消費税を伝える書類", 96)
    out += grp(220, 700, pop(t, 0.15), shop(110, 590))
    out += grp(860, 700, pop(t, 0.3), person(860, 700, BLU))
    out += grp(220, 890, pop(t, 0.25), pill(220, 890, "売り手", 44, 220))
    out += grp(860, 890, pop(t, 0.4), pill(860, 890, "買い手", 44, 220))
    t1 = 0.3 * T
    p = prog(t, t1, 0.9)
    out += doc(380 + 320 * p, 700 - 70 * math.sin(p * math.pi), pop(t, t1), rot=-8 + 8 * p)
    out += grp(540, 965, pop(t, t1 + 0.9), txt(540, 980, "税率と税額を正確に", 44, BLK))
    return out


def d2(t, T):
    out = head(t, "会社やお店は", 80, "この書類を保存する", 96)
    t0, t1, t2 = 0.06 * T, 0.3 * T, 0.62 * T
    out += grp(330, 575, pop(t, t0, 0.3), txt(120, 591, "売上でもらった消費税", 44, BLK, "start"))
    out += hbar(120, 607, 620 * prog(t, t0 + 0.15, 0.6), GLD)
    out += grp(330, 720, pop(t, t1, 0.3), txt(120, 736, "仕入れで払った消費税", 44, BLK, "start"))
    w2 = 360 * prog(t, t1 + 0.15, 0.6)
    out += hbar(120, 752, w2, BLU)
    out += doc(860, 730 + 6 * math.sin(t * 5), 0.85 * pop(t, t1 + 0.4))
    q = prog(t, t2, 0.5)
    if q > 0:
        out += f'<rect x="{740 - 260 * q:.1f}" y="607" width="{260 * q:.1f}" height="62" rx="8" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
        out += f'<line x1="480" y1="680" x2="480" y2="748" stroke="{BLK}" stroke-width="6" stroke-dasharray="10 8"/>'
    out += grp(610, 638, pop(t, t2 + 0.4, 0.25), txt(610, 654, "納める分", 40, WHT))
    out += grp(470, 915, pop(t, t2 + 0.3), pill(470, 915, "書類があれば差し引ける", 44, 600, PNK))
    return out


def d3(t, T):
    out = head(t, "番号を出せるのは", 80, "登録した事業者だけ", 96)
    g = card(110, 570, 860, 210)
    g += f'<rect x="134" y="620" width="70" height="110" rx="10" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>' + txt(169, 700, "T", 70, WHT)
    out += grp(540, 675, pop(t, 0.15), g)
    for k in range(13):
        tk = 0.18 * T + k * 0.03 * T
        x = 216 + k * 57.5
        b = f'<rect x="{x:.1f}" y="630" width="50" height="90" rx="8" fill="{YEL}" stroke="{BLK}" stroke-width="5"/>' + txt(x + 25, 694, NUM[k], 50, BLK)
        out += grp(x + 25, 675, pop(t, tk, 0.2), b)
    t2 = 0.62 * T
    st = (f'<circle cx="800" cy="890" r="88" fill="{WHT}" stroke="{RED}" stroke-width="12"/><circle cx="800" cy="890" r="70" fill="none" stroke="{RED}" stroke-width="5"/>'
          + txt(800, 912, "登録", 62, RED))
    out += grp(800, 890, pop(t, t2), st, rot=-14)
    out += grp(380, 890, pop(t, 0.18 * T + 0.4 * T), pill(380, 890, "Tと数字13桁", 50, 420))
    return out


def d4(t, T):
    out = head(t, "個人のお店の番号は", 80, "マイナンバーとは別", 96)
    bar = f'<rect x="120" y="565" width="840" height="110" rx="55" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    n = int(clamp((t - 0.3 * T) / (0.25 * T)) * 14 + 0.001)
    cur = "｜" if int(t * 4) % 2 == 0 and n < 14 else ""
    bar += txt(170, 640, ("T" + NUM)[:n] + cur, 54, BLK, "start")
    bar += f'<circle cx="880" cy="620" r="46" fill="{PNK}" stroke="{BLK}" stroke-width="7"/><circle cx="874" cy="614" r="16" fill="none" stroke="{WHT}" stroke-width="7"/><line x1="886" y1="626" x2="900" y2="640" stroke="{WHT}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(540, 620, pop(t, 0.15), bar)
    t2 = 0.58 * T
    res = card(170, 715, 740, 150, grp(250, 790, 0.5, shop(140, 680)) + txt(590, 808, "お店・会社の名前", 52, BLK))
    out += grp(540, 790, pop(t, t2), res)
    out += grp(540, 940, pop(t, t2 + 0.35), pill(540, 940, "番号から名前を調べられる", 44, 640, GRN))
    return out


def d5(t, T):
    out = head(t, "次の買い物で", 80, "Tを探してみよう", 110)
    g = paper(400, 545, 280, 250) + txt(540, 600, "レシート", 34, BLK)
    g += f'<rect x="430" y="630" width="160" height="18" rx="6" fill="{GRY}"/><rect x="430" y="670" width="120" height="18" rx="6" fill="{GRY}"/>'
    g += f'<rect x="424" y="718" width="232" height="56" rx="8" fill="{YEL}" stroke="{PNK}" stroke-width="6"/>' + txt(436, 762, "T", 40, PNK, "start") + txt(464, 758, NUM, 22, BLK, "start")
    out += grp(540, 680, pop(t, 0.15), g)
    gx = 540 + 90 * math.sin(t * 2.5)
    out += grp(gx, 700, pop(t, 0.35), glass(gx, 700 + 30 * math.cos(t * 2.5), 54))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["レシートの、ティーから始まる13桁。", "これは、インボイスの登録番号です。"], cap="インボイスの登録番号", note="※画面の番号は見本です", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop")] + [(f"f{0.2 + k * 0.09:.2f}", "tick") for k in range(5)] + [("f0.65", "ding")]),
    dict(narr=["インボイスは、消費税の税率や税額を、正確に伝える書類。"], cap="消費税を伝える書類", note="※インボイス制度は2023年10月1日から", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.3", "swish"), ("f0.3+0.9", "ding")]),
    dict(narr=["お店が、仕入れで払った消費税を差し引くには、この書類の保存が必要。"], cap="保存すると差し引ける", note="※仕入税額控除（しいれぜいがくこうじょ）", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.06", "tick"), ("f0.3", "tick"), ("f0.3+0.4", "pop"), ("f0.62", "swish"), ("f0.62+0.3", "ding")]),
    dict(narr=["番号を出せるのは、税務署に登録した事業者だけ。"], cap="登録した事業者だけ", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop")] + [(f"f{0.18 + k * 0.09:.2f}", "tick") for k in range(5)] + [("f0.62", "drop"), ("f0.62+0.3", "ding")]),
    dict(narr=["個人のお店の番号は、マイナンバーとは別。", "国税庁のサイトで、名前を調べられます。"], cap="番号から名前がわかる", note="※国税庁 インボイス制度の公表サイト", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "tick"), ("f0.4", "tick"), ("f0.5", "tick"), ("f0.58", "pop"), ("f0.58+0.35", "ding")]),
    dict(narr=["次の買い物で、ティーを探してみて。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v139_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v139_invoicebango.mp4")
