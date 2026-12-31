"""#151 会社の健康診断（費用は会社・年1回・働く人も受ける義務）
厚生労働省「労働安全衛生法に基づく健康診断を実施しましょう」:
・事業者は、労働安全衛生法第66条に基づき、労働者に対して、医師による健康診断を実施しなければならない。
・雇入時の健康診断＝常時使用する労働者・雇入れの際／定期健康診断＝常時使用する労働者・1年以内ごとに1回。
・健康診断結果は、労働者に通知しなければならない。／労働者は、事業者が行う健康診断を受けなければならない。
厚生労働省 Q&A「健康診断の費用は労働者と使用者のどちらが負担するものなのでしょうか？」:
・法により事業者に実施が義務付けられている以上、当然に事業者が負担すべきもの。
厚生労働省 Q&A「健康診断を受けている間の賃金はどうなるのでしょうか？」:
・一般健康診断の受診時間の賃金は労使間の協議で定める。円滑な受診のため、支払うことが望ましい。
  （特殊健康診断の受診時間は労働時間で、賃金の支払いが必要）
石川労働局 FAQ・新潟労働局リーフレット:
・パート・アルバイトも要件を満たせば対象：1年以上使用される予定など＋1週間の所定労働時間が同種の業務の通常の労働者の4分の3以上。
Sources (fetched 2026-12-31 JST):
https://www.mhlw.go.jp/file/06-Seisakujouhou-11200000-Roudoukijunkyoku/0000103900.pdf
https://www.mhlw.go.jp/seisakunitsuite/bunya/koyou_roudou/roudoukijun/faq/1.html
https://www.mhlw.go.jp/seisakunitsuite/bunya/koyou_roudou/roudoukijun/faq/2.html
https://jsite.mhlw.go.jp/ishikawa-roudoukyoku/content/contents/001145635.pdf
https://jsite.mhlw.go.jp/niigata-roudoukyoku/content/contents/29.3.7parttimekenshin.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN, GRY = "#FFD9B0", "#D8D8D8"


def person(cx, cy, col=BLU):
    return (f'<path d="M{cx-70} {cy+130} Q{cx-70} {cy+44} {cx} {cy+44} Q{cx+70} {cy+44} {cx+70} {cy+130} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="52" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>'
            f'<circle cx="{cx-16}" cy="{cy-4}" r="6" fill="{BLK}"/><circle cx="{cx+16}" cy="{cy-4}" r="6" fill="{BLK}"/>'
            f'<path d="M{cx-14} {cy+18} Q{cx} {cy+30} {cx+14} {cy+18}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')


def office(x, y, w=250, h=330):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{GRY}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(3):
        for c in range(3):
            out += f'<rect x="{x+28+c*70}" y="{y+84+r*64}" width="46" height="40" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    return out + f'<rect x="{x+45}" y="{y+14}" width="{w-90}" height="54" rx="8" fill="{BLK}"/>' + txt(x + w / 2, y + 56, "会社", 40, YEL)


def bill(cx, cy):
    return (f'<rect x="{cx-125}" y="{cy-62}" width="250" height="124" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
            + txt(cx, cy - 8, "健診の費用", 40) + txt(cx, cy + 44, "¥ ¥ ¥", 40, PNK))


def d0(t, T):
    out = head(t, "会社の健康診断の費用", 80, "払うのは会社", 124)
    out += grp(230, 790, pop(t, 0.1), person(230, 760 - 8 * abs(math.sin(t * 4))))
    out += grp(815, 765, pop(t, 0.15), office(690, 600))
    t1 = 0.45 * T
    p = prog(t, t1, 0.9)
    bx, by = 330 + 230 * p, 620 - 60 * math.sin(math.pi * p) + (2 if p < 1 else 0)
    wob = 6 * math.sin(t * 7) * (1 - p)
    out += grp(bx, by, pop(t, 0.3), bill(bx, by), rot=wob)
    return out + grp(510, 930, pop(t, t1 + 0.9) * (1 + 0.04 * math.sin(t * 8)), pill(510, 930, "会社が負担", 58, 380, PNK))


def d1(t, T):
    out = head(t, "健康診断は会社の義務", 84, "1年に1回", 130)
    cx, cy, r = 320, 765, 165
    n = int(clamp((t - 0.3) / (0.6 * T)) * 12 + 0.001)
    ring = ""
    for k in range(12):
        a = 2 * math.pi * k / 12
        x, y = cx + r * math.sin(a), cy - r * math.cos(a)
        on = k < n
        ring += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{32 if on else 26}" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="6"/>'
        ring += txt(x, y + 12, str(k + 1), 32, WHT if on else BLK)
    ring += txt(cx, cy + 34, "1年", 96)
    out += grp(cx, cy, pop(t, 0.1), ring)
    out += grp(770, 670, pop(t, 0.3 + 0.6 * T) * (1 + 0.03 * math.sin(t * 8)), pill(770, 670, "年に1回", 64, 380, PNK))
    out += grp(770, 850, pop(t, 0.78 * T), pill(770, 850, "入社のときも", 52, 400, BLU))
    return out


def d2(t, T):
    out = head(t, "はたらく人にも", 84, "受ける義務", 130)
    px = 200 + 170 * prog(t, 0.3, 1.0)
    out += grp(px, 800, pop(t, 0.1), person(px, 790 - 10 * abs(math.sin(t * 6)) * (1 if t < 1.3 else 0), GRN))
    out += grp(495, 640, pop(t, 0.15) * 1.25, icon("hospital", 430, 570))
    t1 = 0.5 * T
    sheet = f'<rect x="650" y="570" width="300" height="400" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(800, 640, "結果", 52)
    for k in range(3):
        w = 180 * prog(t, t1 + 0.3 + k * 0.25, 0.3)
        y = 690 + k * 80
        sheet += f'<rect x="740" y="{y}" width="{w:.1f}" height="22" rx="8" fill="{BLK}"/>' if w > 1 else ""
        c = pop(t, t1 + 0.5 + k * 0.25, 0.25)
        sheet += grp(700, y + 11, c, f'<path d="M682 {y+10} L695 {y+24} L720 {y-6}" fill="none" stroke="{GRN}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    out += grp(800, 770, pop(t, t1), sheet)
    return out + grp(800, 925, pop(t, t1 + 1.1), pill(800, 925, "本人に通知", 40, 250, PNK))


def d3(t, T):
    out = head(t, "パートでも", 84, "4分の3以上で対象", 100)
    x0, full = 130, 760
    lim = x0 + full * 0.75
    out += grp(300, 600, pop(t, 0.1), txt(x0, 606, "正社員の週の時間", 44, BLK, "start"))
    out += hbar(x0, 625, full * prog(t, 0.2, 0.6), GLD, 84)
    out += grp(300, 760, pop(t, 0.3), txt(x0, 766, "パートの週の時間", 44, BLK, "start"))
    t1 = 0.35 * T
    p = prog(t, t1, 1.2)
    w = full * 0.8 * p
    out += hbar(x0, 785, w, PNK if w >= full * 0.75 else GRN, 84)
    out += f'<line x1="{lim:.1f}" y1="610" x2="{lim:.1f}" y2="890" stroke="{BLK}" stroke-width="8" stroke-dasharray="18 10"/>'
    out += grp(lim, 935, pop(t, 0.4), txt(lim, 950, "4分の3", 56, BLK))
    return out + grp(330, 950, pop(t, t1 + 1.1) * (1 + 0.04 * math.sin(t * 8)), pill(330, 950, "対象になる", 54, 380, PNK))


def d4(t, T):
    out = head(t, "受けている時間の賃金", 80, "話し合いで決まる", 104)
    cx, cy, r = 290, 730, 150
    clock = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{BLK}" stroke-width="10"/>'
    for k in range(12):
        a = 2 * math.pi * k / 12
        clock += f'<line x1="{cx+(r-24)*math.sin(a):.1f}" y1="{cy-(r-24)*math.cos(a):.1f}" x2="{cx+(r-10)*math.sin(a):.1f}" y2="{cy-(r-10)*math.cos(a):.1f}" stroke="{BLK}" stroke-width="6"/>'
    a = t * 1.6
    clock += f'<line x1="{cx}" y1="{cy}" x2="{cx+105*math.sin(a):.1f}" y2="{cy-105*math.cos(a):.1f}" stroke="{PNK}" stroke-width="12" stroke-linecap="round"/>'
    clock += f'<line x1="{cx}" y1="{cy}" x2="{cx+65*math.sin(a/12+1):.1f}" y2="{cy-65*math.cos(a/12+1):.1f}" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="12" fill="{BLK}"/>'
    out += grp(cx, cy, pop(t, 0.1), clock)
    out += grp(cx, 950, pop(t, 0.3), txt(cx, 964, "受けている時間", 44))
    t1 = 0.5 * T
    by = 690 - 12 * abs(math.sin(t * 4))
    q = t < t1
    out += grp(720, by, pop(t, 0.3), coin(720, by, 90) if not q else
               f'<circle cx="720" cy="{by:.1f}" r="90" fill="{WHT}" stroke="{BLK}" stroke-width="7" stroke-dasharray="20 12"/>' + txt(720, by + 40, "？", 110))
    return out + grp(720, 890, pop(t, t1) * (1 + 0.03 * math.sin(t * 8)), pill(720, 890, "払うのが望ましい", 48, 480, PNK))


def d5(t, T):
    out = head(t, "健康診断は会社の義務", 84, "費用も会社が負担", 104)
    for k, (lab, col) in enumerate((("年1回 会社が行う", BLU), ("はたらく人も受ける", GRN))):
        cx = 540 + 30 * math.sin(t * 3 + k * 2.5)
        out += grp(540, 600 + k * 125, pop(t, 0.15 + k * 0.2), pill(cx, 600 + k * 125, lab, 52, 620, col))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["会社の健康診断。", "費用を払うのは、あなたではなく、会社です。"], cap="健診の費用は会社が負担", note="※法律で義務づけられた健康診断", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.45", "swish"), ("f0.45+0.9", "ding")]),
    dict(narr=["会社には、ねんに1回、行う義務があります。", "入社のときも、行います。"], cap="年1回は会社の義務", note="※常時使用する労働者が対象", draw=d1,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), ("f0.3", "tick"), ("f0.6+0.3", "ding"), ("f0.78", "pop")]),
    dict(narr=["はたらく人にも、受ける義務があります。", "結果は、本人に知らされます。"], cap="働く人も受ける義務", draw=d2,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.5", "pop"), ("f0.5+0.5", "tick"), ("f0.5+0.75", "tick"), ("f0.5+1.0", "tick")]),
    dict(narr=["パートでも、週の時間が正社員の4ぶんの3以上など、条件に合えば対象です。"], cap="パートも条件に合えば対象", note="※1年以上使用される予定などの条件あり", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), ("f0.35", "swish"), ("f0.35+1.1", "ding")]),
    dict(narr=["ただし、その時間の給料は、話し合いで決まります。", "国は、払うのが望ましいとしています。"], cap="その時間の賃金は話し合い", note="※一般の健康診断の場合", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), (0.3, "pop"), ("f0.5", "ding")]),
    dict(narr=["健康診断は、会社の義務で、費用も会社。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v151_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v151_kenkoshindan.mp4")
