"""#138 医療費控除の領収書は「出さずに5年保管」（医療費控除の明細書・医療費通知）
国税庁 No.1119 医療費控除に関する手続について（令和8年4月1日現在法令等）:
・医療費控除を受けるには、領収書をもとに作成した「医療費控除の明細書」を確定申告書に添付する（領収書の提出は不要）。
・医療費の領収書は、確定申告期限等から5年間、自宅等で保存する必要がある。税務署から提出・提示を求められることがある。
・保険者が出す「医療費通知」（医療費のお知らせ）で必要な6項目（被保険者の氏名／療養を受けた年月／療養を受けた者の氏名／
  医療機関等の名称／支払った医療費の額／保険者の名称）が書かれたものを添付すると、明細書の記入を簡略化でき、
  その分の領収書の保存も不要。
Sources (fetched 2026-12-27 JST):
国税庁 No.1119 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1119.htm
国税庁 リーフレット「医療費控除は“医療費控除の明細書”の添付が必要です」 https://www.nta.go.jp/publication/pamph/pdf/0019011-012.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#DDDDDD"


def receipt(cx, cy, s=1.0, rot=0.0, col=WHT):
    w, h = 120, 160
    x, y = cx - w / 2, cy - h / 2
    zig = " ".join(f"L{x + w - k * 20:.0f} {y + h + (12 if k % 2 else 0):.0f}" for k in range(1, 7))
    g = (f'<path d="M{x} {y} L{x+w} {y} L{x+w} {y+h} {zig} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="{cx-16}" y="{y+22}" width="32" height="12" fill="{PNK}"/><rect x="{cx-6}" y="{y+12}" width="12" height="32" fill="{PNK}"/>'
         f'<line x1="{x+20}" y1="{y+70}" x2="{x+w-20}" y2="{y+70}" stroke="{BLK}" stroke-width="6"/>'
         f'<line x1="{x+20}" y1="{y+96}" x2="{x+w-20}" y2="{y+96}" stroke="{BLK}" stroke-width="6"/>'
         f'<line x1="{x+50}" y1="{y+126}" x2="{x+w-20}" y2="{y+126}" stroke="{PNK}" stroke-width="8"/>')
    return grp(cx, cy, s, g, rot=rot)


def batsu(cx, cy, r=42, sw=18):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round"/>')


def sheet(x, y, w, h, title):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="74" rx="12" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(x + w / 2, y + 54, title, 46, WHT))


def glass(cx, cy, r=66):
    return (f'<line x1="{cx+r*0.7:.1f}" y1="{cy+r*0.7:.1f}" x2="{cx+r*1.55:.1f}" y2="{cy+r*1.55:.1f}" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{WHT}" fill-opacity="0.45" stroke="{BLK}" stroke-width="12"/>')


def d0(t, T):
    out = head(t, "医療費控除の領収書", 80, "出さずに 5年保管", 100)
    out += grp(300, 710, pop(t, 0.1), card(110, 560, 380, 300, txt(300, 628, "税務署に出す", 46)))
    out += grp(780, 710, pop(t, 0.2), card(590, 560, 380, 300, txt(780, 628, "家で保管", 46)))
    t1, t2 = 0.22 * T, 0.38 * T
    p = prog(t, t2, 0.6)
    rx = 300 + 480 * p
    ry = 750 - 150 * math.sin(p * math.pi) + (6 * math.sin(t * 5) if p >= 1 else 0)
    out += receipt(rx, ry, pop(t, 0.3), rot=360 * p)
    if p < 0.05:
        out += grp(300, 750, pop(t, t1), batsu(300, 750, 62, 20))
    out += grp(300, 930, pop(t, t1 + 0.2), pill(300, 930, "出さない", 46, 280, RED))
    out += grp(780, 930, pop(t, t2 + 0.6), pill(780, 930, "5年間", 60, 300, PNK))
    return out


def d1(t, T):
    out = head(t, "かわりに出すのは", 80, "医療費控除の明細書", 96)
    for k in range(3):
        out += receipt(170 + k * 62, 700 + k * 46, pop(t, 0.15 + k * 0.15), rot=-10 + k * 10)
    ta = 0.3 * T
    q = prog(t, ta, 0.4)
    if q > 0:
        out += f'<polygon points="400,740 {400+70*q:.1f},740 {400+70*q:.1f},712 {400+70*q+46:.1f},765 {400+70*q:.1f},818 {400+70*q:.1f},790 400,790" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
    g = sheet(550, 550, 410, 440, "明細書")
    for k, lab in enumerate(("A病院", "B薬局", "C歯科")):
        tk = 0.42 * T + k * 0.14 * T
        yy = 650 + k * 108
        g += grp(640, yy + 40, pop(t, tk, 0.25), txt(575, yy + 54, lab, 40, BLK, "start"))
        g += hbar(725, yy + 12, (210 - k * 45) * prog(t, tk + 0.1, 0.4), GLD, 56)
    out += grp(755, 770, pop(t, 0.2), g)
    return out


def d2(t, T):
    out = head(t, "申告のしめきりから", 80, "5年間は保管", 120)
    for k in range(5):
        tk = 0.08 * T + k * 0.09 * T
        x = 105 + k * 178
        on = t > tk
        bump = 1 + 0.14 * max(0, 1 - abs(t - tk - 0.06) / 0.1)
        g = f'<rect x="{x}" y="580" width="158" height="200" rx="16" fill="{GLD if on else WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(x + 79, 706, f"{k+1}年", 62, BLK)
        out += grp(x + 79, 680, pop(t, 0.1 + k * 0.05, 0.25) * bump, g)
    t2 = 0.58 * T
    if t > t2:
        gx = 540 + 330 * math.sin((t - t2) * 2.2)
        out += grp(gx, 680, pop(t, t2), glass(gx, 670))
    out += grp(540, 915, pop(t, t2 + 0.2), pill(540, 915, "見せてと言われることがある", 46, 700, PNK))
    return out


def d3(t, T):
    out = head(t, "医療費のお知らせも", 80, "明細書に使える", 110)
    # envelope
    ex, ey = 120, 640
    env = (f'<rect x="{ex}" y="{ey}" width="300" height="190" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
           f'<path d="M{ex} {ey+6} L{ex+150} {ey+110} L{ex+300} {ey+6}" fill="none" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    t1 = 0.25 * T
    p = prog(t, t1, 0.7)
    nx, ny = 270 + 400 * p, 700 - 90 * math.sin(p * math.pi) + 20 * p
    note = (f'<rect x="{nx-95:.1f}" y="{ny-70:.1f}" width="190" height="140" rx="10" fill="#E9FFF3" stroke="{BLK}" stroke-width="7"/>'
            + txt(nx, ny - 14, "医療費の", 34, BLK) + txt(nx, ny + 34, "お知らせ", 34, BLK))
    sh = sheet(600, 550, 350, 340, "明細書")
    out += grp(775, 720, pop(t, 0.15), sh)
    out += grp(270, 735, pop(t, 0.1), env)
    out += grp(nx, ny, pop(t, t1), note)
    if p >= 1:  # clip
        out += grp(760, 640, pop(t, t1 + 0.7, 0.25), f'<rect x="748" y="606" width="24" height="70" rx="12" fill="none" stroke="{PNK}" stroke-width="9"/>')
    out += grp(270, 900, pop(t, 0.2), txt(270, 890, "健康保険から届く", 36, BLK))
    t2 = 0.62 * T
    out += grp(250, 950, pop(t, t2), pill(250, 950, "記入を省略", 42, 300, GRN))
    out += grp(700, 950, pop(t, t2 + 0.35), pill(700, 950, "その分の領収書は保管不要", 40, 540, GRN))
    return out


def d4(t, T):
    out = head(t, "ただし明細書は", 80, "領収書を見て作る", 104)
    out += receipt(260, 740 + 6 * math.sin(t * 4), 1.9 * pop(t, 0.15))
    for k, lab in enumerate(("だれが", "どこで", "いくら")):
        tk = 0.3 * T + k * 0.15 * T
        y = 615 + k * 125
        q = prog(t, tk, 0.4)
        if q > 0:
            out += f'<line x1="390" y1="{720 + k * 30}" x2="{390 + 200 * q:.1f}" y2="{720 + k * 30 + (y - 720 - k * 30) * q:.1f}" stroke="{BLK}" stroke-width="8" stroke-linecap="round" stroke-dasharray="4 18"/>'
        out += grp(770, y, pop(t, tk + 0.3), pill(770, y, lab, 54, 360, BLU))
    return out


def d5(t, T):
    out = head(t, "医療費の領収書は", 80, "捨てずに5年", 120)
    bx, by = 380, 690
    for k in range(3):
        tk = 0.15 + k * 0.3
        p = prog(t, tk, 0.5)
        out += receipt(450 + k * 90, 560 + 110 * p, 0.8 * pop(t, tk, 0.2), rot=-12 + k * 12)
    box = (f'<rect x="{bx}" y="{by}" width="320" height="150" rx="14" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
           + txt(bx + 160, by + 102, "5年", 80, BLK))
    out += grp(540, 765, pop(t, 0.1), box)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["医療費控除の領収書は、税務署に出しません。", "家で5年、保管します。"], cap="領収書は家で5年保管", draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.22", "drop"), ("f0.38", "swish"), ("f0.38+0.6", "ding")]),
    dict(narr=["かわりに出すのは、明細書。", "払った金額をまとめた紙です。"], cap="出すのは「明細書」", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "swish"), ("f0.42", "tick"), ("f0.56", "tick"), ("f0.70", "tick")]),
    dict(narr=["保管は、申告のしめきりから5年間。", "税務署に、見せてと言われることがあります。"], cap="申告期限から5年間", draw=d2,
         sfx=[(0.0, "whoosh")] + [(f"f{0.08 + k * 0.09:.2f}", "tick") for k in range(5)] + [("f0.58", "pop"), ("f0.58+0.2", "ding")]),
    dict(narr=["健康保険から届く、医療費のお知らせも使えます。", "その分は、記入も、領収書の保管も不要。"], cap="医療費のお知らせも使える",
         note="※必要な項目が書かれた医療費通知の場合", draw=d3,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.25", "swish"), ("f0.25+0.7", "tick"), ("f0.62", "pop"), ("f0.62+0.35", "ding")]),
    dict(narr=["ただし明細書は、領収書を見て書くもの。"], cap="領収書がないと書けない", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3+0.3", "pop"), ("f0.45+0.3", "pop"), ("f0.6+0.3", "pop")]),
    dict(narr=["領収書は、捨てずに5年。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.45, "pop"), (0.75, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v138_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v138_iryohiryoshusho.mp4")
