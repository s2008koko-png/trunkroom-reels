"""#132 還付金はいつ届く（確定申告でもどるお金）
自宅や税理士事務所等からe-Taxで提出された還付申告は3週間程度で処理。
確定申告期間中の還付金の支払手続は、おおむね1か月から1か月半程度。
訂正申告など複数回の申告・書類の不備・書面による別送書類の提出がある場合は、e-Taxでも3週間程度の対象外。
還付申告書は、その年の翌年1月1日から5年間提出できる（確定申告期間とは関係なく提出できる）。
受取：預貯金口座への振込み（申告者本人の氏名のみの口座。屋号が入った口座は不可）／ゆうちょ銀行・郵便局の窓口／公金受取口座。
Sources (fetched 2026-12-25 JST):
国税庁 【税金の還付】 https://www.nta.go.jp/taxes/shiraberu/shinkoku/qa/11.htm
国税庁 No.2030 還付申告 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2030.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"


def maru(cx, cy, r=46, sw=16):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="{sw}"/>'


def batsu(cx, cy, r=42):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>')


def paper(cx, cy, s=1.0, rot=0.0, label="申告"):
    g = f'<rect x="{cx-70}" y="{cy-90}" width="140" height="180" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    g += txt(cx, cy - 40, label, 40, BLK)
    for k in range(3):
        g += f'<line x1="{cx-46}" y1="{cy-5+k*30}" x2="{cx+46}" y2="{cy-5+k*30}" stroke="{GRY}" stroke-width="8" stroke-linecap="round"/>'
    return grp(cx, cy, s, g, rot=rot)


def calpage(cx, cy, month, day, col=RED, s=1.0):
    g = (f'<rect x="{cx-120}" y="{cy-130}" width="240" height="260" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-120} {cy-60} L{cx-120} {cy-112} Q{cx-120} {cy-130} {cx-102} {cy-130} L{cx+102} {cy-130} Q{cx+120} {cy-130} {cx+120} {cy-112} L{cx+120} {cy-60} Z" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
         + txt(cx, cy - 76, month, 50, WHT) + txt(cx, cy + 90, day, 150, BLK))
    return grp(cx, cy, s, g)


def passbook(cx, cy, name, s=1.0):
    g = (f'<rect x="{cx-170}" y="{cy-95}" width="340" height="190" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-170}" y="{cy-95}" width="340" height="56" rx="16" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
         + txt(cx, cy - 54, "口座の名義", 36, WHT) + txt(cx, cy + 40, name, 44, BLK))
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "確定申告でもどるお金", 76, "早ければ3週間ほど", 100)
    out += txt(345, 582, "申告した日から", 44)
    t1 = 0.3 * T
    for k in range(21):
        r, c = divmod(k, 7)
        x, y = 100 + c * 70, 610 + r * 92
        tk = t1 + k * 0.07
        on = t > tk
        b = 1 + 0.25 * max(0, 1 - abs(t - tk - 0.05) / 0.08)
        g = f'<rect x="{x}" y="{y}" width="60" height="80" rx="10" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="6"/>' + txt(x + 30, y + 54, str(k + 1), 34, WHT if on else GRY)
        out += grp(x + 30, y + 40, b, g)
    t2 = t1 + 21 * 0.07
    out += grp(800, 640, 1.5, icon("wallet", 735, 560))
    p = prog(t, t2, 0.5)
    if 0 < p < 1:
        out += coin(620 + 170 * p, 760 - 140 * math.sin(p * math.pi), 34)
    out += grp(800, 880, pop(t, t2 + 0.4), txt(800, 912, "3週間", 110, PNK))
    return out


def d1(t, T):
    out = head(t, "申告シーズンの目安は", 80, "1か月〜1か月半", 110)
    u = 17.5
    # row 0: e-Tax 21 days
    t0 = 0.08 * T
    out += grp(300, 590, pop(t, t0, 0.3), txt(130, 606, "自宅からe-Tax", 44, BLK, "start"))
    out += hbar(130, 624, 21 * u * prog(t, t0 + 0.15, 0.6), PNK, h=70)
    out += grp(800, 590, pop(t, t0 + 0.6, 0.3), txt(950, 606, "3週間ほど", 52, PNK, "end"))
    # row 1: season 30-45 days
    t1 = 0.45 * T
    out += grp(300, 760, pop(t, t1, 0.3), txt(130, 776, "シーズン中の目安", 44, BLK, "start"))
    p = prog(t, t1 + 0.15, 0.9)
    w = 45 * u * p
    out += hbar(130, 794, w, GRY, h=70)
    out += hbar(130, 794, min(w, 30 * u), BLK, h=70)
    out += grp(800, 760, pop(t, t1 + 0.9, 0.3), txt(950, 776, "1か月〜1か月半", 48, BLK, "end"))
    out += grp(540, 940, pop(t, 0.78 * T), pill(540, 940, "e-Taxのほうが早い", 48, 560, PNK))
    return out


def d2(t, T):
    out = head(t, "もどる申告は", 80, "1月1日から出せる", 104)
    out += calpage(260, 720, "1月", "1", RED, pop(t, 0.2))
    out += grp(260, 750, pop(t, 0.3 * T), maru(260, 750, 96, 18))
    # 5-year timeline
    t1 = 0.5 * T
    p = prog(t, t1, 1.0)
    x0, x1, y = 460, 950, 720
    out += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{WHT}" stroke-width="34" stroke-linecap="round"/>'
    if p > 0:
        out += f'<line x1="{x0}" y1="{y}" x2="{x0+(x1-x0)*p:.1f}" y2="{y}" stroke="{PNK}" stroke-width="34" stroke-linecap="round"/>'
    for k in range(6):
        x = x0 + (x1 - x0) * k / 5
        out += f'<line x1="{x:.0f}" y1="{y-34}" x2="{x:.0f}" y2="{y+34}" stroke="{BLK}" stroke-width="6"/>'
    out += grp(705, 640, pop(t, t1 + 0.9), txt(705, 660, "5年間 出せる", 60, PNK))
    out += grp(705, 800, pop(t, t1), txt(705, 815, "翌年1月1日から", 40, BLK))
    out += grp(540, 940, pop(t, 0.3 * T + 0.3), pill(540, 940, "確定申告の時期を待たなくていい", 42, 760))
    return out


def d3(t, T):
    out = head(t, "受け取りは", 80, "自分の名義の口座", 104)
    out += passbook(290, 690, "ヤマダ タロウ", pop(t, 0.2))
    out += passbook(790, 690, "〇〇商店 ヤマダ", pop(t, 0.35))
    t1, t2 = 0.3 * T, 0.6 * T
    out += grp(462, 585, pop(t, t1), maru(462, 585, 40, 14))
    out += grp(940, 600, pop(t, t2), batsu(940, 600, 36))
    out += grp(290, 870, pop(t, t1 + 0.2), pill(290, 870, "本人の名前だけ", 42, 380, GRN))
    out += grp(790, 870, pop(t, t2 + 0.2), pill(790, 870, "お店の名前入り", 42, 380, RED))
    # coins drop into the left passbook
    for k in range(3):
        p = clamp((t - t1 - 0.5 - k * 0.3) / 0.45)
        if 0 < p < 1:
            out += coin(290 + (k - 1) * 30, 540 + 90 * p, 26)
    return out


def d4(t, T):
    out = head(t, "ただし不備があると", 80, "もっとかかる", 120)
    sh = 8 * math.sin(t * 30) if 0.3 * T < t < 0.3 * T + 0.5 else 0
    out += paper(270 + sh, 720, 1.35 * pop(t, 0.2), rot=-6)
    out += grp(270, 720, pop(t, 0.3 * T), batsu(270, 730, 70))
    # clock: the hand keeps turning
    cx, cy, r = 740, 720, 130
    c = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{BLK}" stroke-width="10"/>'
    for k in range(12):
        a = k * math.pi / 6
        c += f'<line x1="{cx+math.sin(a)*(r-24):.1f}" y1="{cy-math.cos(a)*(r-24):.1f}" x2="{cx+math.sin(a)*(r-10):.1f}" y2="{cy-math.cos(a)*(r-10):.1f}" stroke="{BLK}" stroke-width="6"/>'
    a = t * 2.4
    c += f'<line x1="{cx}" y1="{cy}" x2="{cx+math.sin(a)*90:.1f}" y2="{cy-math.cos(a)*90:.1f}" stroke="{PNK}" stroke-width="12" stroke-linecap="round"/>'
    c += f'<line x1="{cx}" y1="{cy}" x2="{cx+math.sin(a/12)*56:.1f}" y2="{cy-math.cos(a/12)*56:.1f}" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="12" fill="{BLK}"/>'
    out += grp(cx, cy, pop(t, 0.35), c)
    out += grp(540, 940, pop(t, 0.55 * T), pill(540, 940, "不備・出し直しは3週間の対象外", 42, 760, RED))
    return out


def d5(t, T):
    out = head(t, "もどるお金は", 80, "早めにe-Taxで", 110)
    # phone sends a paper out, a coin comes back
    ph = (f'<rect x="170" y="560" width="190" height="280" rx="26" fill="{BLK}"/>'
          f'<rect x="186" y="592" width="158" height="204" rx="8" fill="{WHT}"/>' + txt(265, 706, "e-Tax", 44, BLU))
    out += grp(265, 700, pop(t, 0.2), ph)
    cyc = (t % 1.6) / 1.6
    if cyc < 0.5:
        p = cyc / 0.5
        out += paper(400 + 380 * p, 650, 0.45, rot=10 * math.sin(p * 6))
    else:
        p = (cyc - 0.5) / 0.5
        out += coin(780 - 380 * p, 760, 34)
    out += grp(840, 700, pop(t, 0.35), card(760, 610, 170, 180, txt(845, 720, "税", 90, RED)))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["確定申告でもどるお金、いつ届く？", "早ければ、3週間ほどです。"], cap="早ければ3週間ほど", note="※自宅などからe-Taxで出した場合", draw=d0,
         sfx=[(0.0, "whoosh")] + [(f"f0.3+{k*0.21:.2f}", "tick") for k in range(7)] + [("f0.3+1.9", "ding")]),
    dict(narr=["申告シーズン中は、おおむね1か月から1か月半。", "自宅からイータックスなら、3週間ほど。"], cap="e-Taxなら3週間ほど", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.45", "tick"), ("f0.78", "ding")]),
    dict(narr=["もどる申告は、1月1日から出せます。", "期限は、そこから5年間。"], cap="1月1日から5年間", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "ding"), ("f0.5", "swish")]),
    dict(narr=["受け取りは、自分の名義の口座へ。", "お店の名前が入った口座は、使えません。"], cap="本人の名前だけの口座", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.3", "ding"), ("f0.6", "drop")]),
    dict(narr=["ただし、書類の不備や出し直しがあると、もっとかかります。"], cap="不備があるとおそくなる", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "drop"), ("f0.55", "pop")]),
    dict(narr=["もどるお金は、早めにイータックスで。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v132_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v132_kanpukin.mp4")
