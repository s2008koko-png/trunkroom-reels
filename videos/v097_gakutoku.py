"""#097 学生納付特例 — 日本国内に住む人は20歳から国民年金の被保険者で保険料の納付義務（令和8年度 月17,920円）。
学生は申請により在学中の保険料の納付が猶予される（学生納付特例制度）。所得基準は本人のみ（家族の所得は問わない）：
前年所得が 128万円＋扶養親族等の数×38万円＋社会保険料控除等 以下。承認期間は老齢基礎年金の受給資格期間（10年）に
含まれるが、年金額には反映されない。10年以内なら追納でき、3年度目以降の追納には加算額。申請先：市区町村の国民年金窓口・年金事務所など。
Sources (fetched 2026-12-13):
日本年金機構 国民年金保険料の学生納付特例制度
  https://www.nenkin.go.jp/service/kokunen/menjo/20150514.html
日本年金機構 令和8年度版 学生納付特例制度（リーフレット）
  https://www.nenkin.go.jp/service/pamphlet/kokuminnenkin.files/point.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

CRM, GRY = "#FFF3D6", "#BBBBBB"


def cake(cx, cy, t):
    """Birthday cake ~340 wide with two candles; cy = plate level."""
    g = f'<ellipse cx="{cx}" cy="{cy}" rx="200" ry="30" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<rect x="{cx-160}" y="{cy-170}" width="320" height="170" rx="18" fill="{CRM}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<path d="M{cx-160} {cy-120} ' + "".join(f'q20 44 40 0 ' for _ in range(8)) + f'L{cx+160} {cy-152} Q{cx+160} {cy-170} {cx+142} {cy-170} L{cx-142} {cy-170} Q{cx-160} {cy-170} {cx-160} {cy-152} Z" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
    for k, dx in enumerate((-70, 70)):
        f = 1 + 0.18 * math.sin(t * 11 + k * 2)
        g += f'<rect x="{cx+dx-13}" y="{cy-262}" width="26" height="92" rx="6" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>'
        g += f'<ellipse cx="{cx+dx}" cy="{cy-290}" rx="{15*f:.1f}" ry="{26*f:.1f}" fill="{GLD}" stroke="{BLK}" stroke-width="5"/>'
    return g + txt(cx, cy - 40, "20歳", 76, BLK)


def bill(x, y, w=400, h=330):
    g = card(x, y, w, h)
    g += f'<path d="M{x+4} {y+92} L{x+4} {y+24} Q{x+4} {y+4} {x+24} {y+4} L{x+w-24} {y+4} Q{x+w-4} {y+4} {x+w-4} {y+24} L{x+w-4} {y+92} Z" fill="{BLK}"/>'
    g += txt(x + w / 2, y + 68, "国民年金", 52, YEL)
    g += txt(x + w / 2, y + 162, "毎月", 46, BLK)
    return g + txt(x + w / 2, y + 268, "17,920円", 82, PNK)


def gcap(cx, cy, s=1.0, rot=0.0):
    """Graduation cap ~220 wide."""
    g = (f'<path d="M{cx-66} {cy+6} L{cx-66} {cy+62} Q{cx} {cy+96} {cx+66} {cy+62} L{cx+66} {cy+6} Z" fill="{BLK}"/>'
         f'<polygon points="{cx},{cy-56} {cx+118},{cy} {cx},{cy+52} {cx-118},{cy}" fill="{BLK}" stroke="{WHT}" stroke-width="5" stroke-linejoin="round"/>'
         f'<line x1="{cx}" y1="{cy}" x2="{cx+92}" y2="{cy+10}" stroke="{GLD}" stroke-width="7"/><line x1="{cx+92}" y1="{cy+10}" x2="{cx+92}" y2="{cy+74}" stroke="{GLD}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx+92}" cy="{cy+82}" r="12" fill="{GLD}"/>')
    return grp(cx, cy, s, g, rot=rot)


def maru(cx, cy, r=52):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="20"/>'


def batsu(cx, cy, r=48):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>')


def d0(t, T):
    out = head(t, "20歳になると学生でも", 84, "年金 月17,920円", 110)
    out += grp(300, 800, pop(t, 0.15), cake(300, 940, t))
    tb = 0.4 * T
    sh = 8 * math.sin(t * 40) * (1 - clamp((t - tb - 0.3) / 0.5)) if t > tb + 0.3 else 0
    out += grp(760, 760, pop(t, tb), bill(560 + sh, 600), rot=4)
    return out


def d1(t, T):
    out = head(t, "でも学生には", 88, "学生納付特例がある", 96)
    ts = 0.45 * T
    out += grp(540, 715, pop(t, 0.15), bill(340, 550), op=1 - 0.35 * prog(t, ts, 0.3))
    pause = (f'<circle cx="540" cy="715" r="120" fill="{PNK}" stroke="{BLK}" stroke-width="10"/>'
             f'<rect x="488" y="655" width="38" height="120" rx="8" fill="{WHT}"/><rect x="554" y="655" width="38" height="120" rx="8" fill="{WHT}"/>')
    out += grp(540, 715, pop(t, ts) * (1 + 0.03 * math.sin(t * 8)), pause)
    out += gcap(190, 640 - 12 * abs(math.sin(t * 5)), 0.9 * pop(t, 0.3), -10)
    out += grp(540, 945, pop(t, ts + 0.3), pill(540, 945, "在学中は支払いを待ってもらえる", 46, 800))
    return out


def d2(t, T):
    out = head(t, "条件は本人の所得", 92, "128万円以下", 124)
    lx = 700
    out += grp(210, 590, pop(t, 0.15, 0.3), txt(120, 606, "本人の前の年の所得", 48, BLK, "start"))
    out += hbar(120, 630, 420 * prog(t, 0.3, 0.8), GRN, 90)
    out += grp(lx, 600, pop(t, 0.6), f'<line x1="{lx}" y1="560" x2="{lx}" y2="740" stroke="{PNK}" stroke-width="10" stroke-dasharray="18 12"/>' + txt(lx + 20, 606, "128万円", 54, PNK, "start"))
    out += grp(860, 690, pop(t, 0.3 * T + 0.3, 0.3), maru(860, 690, 44))
    t2 = 0.55 * T
    out += grp(210, 810, pop(t, t2, 0.3), txt(120, 826, "親の収入", 48, BLK, "start"))
    out += hbar(120, 850, 640 * prog(t, t2 + 0.15, 0.6), GRY, 90)
    out += grp(700, 895, pop(t, t2 + 0.7) * (1 + 0.03 * math.sin(t * 8)), pill(700, 895, "関係なし", 60, 380, PNK), rot=-5)
    return out


def d3(t, T):
    out = head(t, "猶予された期間は", 88, "年金額がふえない", 104)
    rows = [("年金を受け取る資格の期間", 0.12 * T, True), ("年金の金額", 0.55 * T, False)]
    for k, (lab, t0, ok) in enumerate(rows):
        y = 560 + k * 225
        out += grp(300, y + 30, pop(t, t0, 0.3), txt(120, y + 46, lab, 50, BLK, "start"))
        trk = f'<rect x="120" y="{y+72}" width="640" height="90" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
        out += grp(440, y + 117, pop(t, t0 + 0.1, 0.3), trk)
        if ok:
            w = 632 * prog(t, t0 + 0.4, 0.9)
            if w > 8:
                out += f'<rect x="124" y="{y+76}" width="{w:.1f}" height="82" rx="10" fill="{GRN}"/>'
            out += grp(870, y + 117, pop(t, t0 + 1.2, 0.3), maru(870, y + 117))
        else:
            ww = 40 * abs(math.sin((t - t0) * 6)) * (1 - clamp((t - t0 - 0.4) / 0.9)) if t > t0 + 0.4 else 0
            if ww > 8:
                out += f'<rect x="124" y="{y+76}" width="{ww:.1f}" height="82" rx="10" fill="{GRY}"/>'
            out += grp(870, y + 117, pop(t, t0 + 1.2, 0.3), batsu(870, y + 117))
    return out


def d4(t, T):
    out = head(t, "10年以内なら", 92, "あとから納められる", 96)
    x0, x1, y = 150, 930, 910
    out += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    for k in range(11):
        x = x0 + (x1 - x0) * k / 10
        out += f'<line x1="{x}" y1="{y-18}" x2="{x}" y2="{y+18}" stroke="{BLK}" stroke-width="{9 if k in (0, 10) else 5}" stroke-linecap="round"/>'
    out += txt(x0, y + 66, "猶予", 44) + txt(x1, y + 66, "10年", 50, PNK)
    tm = 0.3 * T
    p = clamp((t - tm) / 1.6)
    cx = x0 + (x1 - x0) * 0.7 * p
    cy = y - 60 - 46 * abs(math.sin(p * math.pi * 4))
    out += grp(cx, cy, pop(t, 0.2), coin(cx, cy, 40))
    out += grp(190, 590, pop(t, 0.15, 0.3), txt(120, 606, "年金の金額", 50, BLK, "start"))
    out += f'<rect x="120" y="630" width="600" height="90" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    w = 592 * (0.75 + 0.25 * prog(t, tm + 1.6, 0.8))
    out += f'<rect x="124" y="634" width="{592*0.75:.1f}" height="82" rx="10" fill="{GLD}"/>'
    if w > 592 * 0.75 + 4:
        out += f'<rect x="{124+592*0.75:.1f}" y="634" width="{w-592*0.75:.1f}" height="82" rx="10" fill="{GRN}"/>'
    out += grp(840, 675, pop(t, tm + 2.0) * (1 + 0.03 * math.sin(t * 8)), txt(745, 698, "ふえる", 66, GRN, "start"))
    return out


def d5(t, T):
    out = head(t, "払えないときは", 92, "放置せず申請を", 120)
    doc = card(420, 560, 240, 270)
    doc += txt(540, 630, "申請書", 54, BLK)
    for k in range(2):
        doc += f'<line x1="455" y1="{680+k*46}" x2="625" y2="{680+k*46}" stroke="{BLK}" stroke-width="7" opacity="0.4" stroke-linecap="round"/>'
    out += grp(540, 695, pop(t, 0.2), doc)
    out += grp(630, 790, pop(t, 0.5, 0.3), f'<circle cx="630" cy="790" r="46" fill="{GRN}" stroke="{BLK}" stroke-width="7"/><path d="M609 791 L625 807 L652 775" fill="none" stroke="{WHT}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
    out += gcap(240, 700 - 22 * abs(math.sin(t * 6)), 0.85 * pop(t, 0.3), -8)
    out += grp(840, 700, pop(t, 0.4), coin(840, 700 - 14 * abs(math.sin(t * 6 + 1)), 52))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["はたちになると、学生でも国民年金。", "月に、1万7920円かかります。"], cap="20歳から国民年金", note="※令和8年度の保険料", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "drop"), ("f0.4+0.3", "ding")]),
    dict(narr=["でも学生は、申請すれば、在学中の支払いを待ってもらえます。"], cap="名前は学生納付特例", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "ding"), ("f0.45+0.3", "pop")]),
    dict(narr=["条件は、本人の所得が128万円以下など。", "親の収入は関係ありません。"], cap="見るのは本人の所得だけ", note="※扶養親族がいない場合の目安", draw=d2,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), ("f0.3+0.3", "ding"), ("f0.55", "tick"), ("f0.55+0.7", "pop")]),
    dict(narr=["この期間は、年金を受け取る資格には数えます。", "でも、年金額はふえません。"], cap="資格は○ 金額は×", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.12", "tick"), ("f0.12+1.2", "ding"), ("f0.55", "tick"), ("f0.55+1.2", "drop")]),
    dict(narr=["10年以内なら、あとから納めて、年金額をふやせます。"], cap="10年以内なら追納できる", note="※3年度目以降は加算額がつく", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "tick"), ("f0.3+0.8", "tick"), ("f0.3+1.6", "ding")]),
    dict(narr=["払えないときは、ほうっておかず、申請を。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", note="※申請は市区町村の窓口・年金事務所", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.5, "tick"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v097_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v097_gakutoku.mp4")
