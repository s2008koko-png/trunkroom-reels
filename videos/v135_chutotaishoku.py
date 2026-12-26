"""#135 年の途中で会社をやめた人の所得税（中途退職で年末調整を受けていないとき）
年の途中で退職し、再就職しなかった場合は年末調整を受けられないため、所得税（及び復興特別所得税）が納め過ぎになることがある。
納め過ぎ分は、翌年以降に確定申告（還付申告）をすれば還付を受けられる。還付申告書は、その年の翌年1月1日から5年間提出できる。
同じ年に再就職した場合は、新しい勤務先で年末調整をするため、納め過ぎは解消される。
源泉徴収票：会社はすべての受給者に翌年1月31日まで（年の中途で退職した人は、退職の日以後1か月以内）に交付しなければならない。
源泉徴収票の源泉徴収税額が「0」の人は、還付される税金はない（No.2030）。
Sources (fetched 2026-12-26 JST):
国税庁 No.1910 中途退職で年末調整を受けていないとき https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1910.htm
国税庁 No.2030 還付申告 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2030.htm
国税庁 No.7411 「給与所得の源泉徴収票」の提出範囲と提出枚数等 https://www.nta.go.jp/taxes/shiraberu/taxanswer/hotei/7411.htm
国税庁 令和8年分 年末調整のしかた https://www.nta.go.jp/publication/pamph/gensen/nencho2026/01.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"


def maru(cx, cy, r=46, sw=16):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="{sw}"/>'


def batsu(cx, cy, r=42, sw=18):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round"/>')


def person(cx, cy, col=BLU, s=1.0):
    g = (f'<path d="M{cx-60} {cy+110} L{cx-60} {cy+40} Q{cx-60} {cy-10} {cx} {cy-10} Q{cx+60} {cy-10} {cx+60} {cy+40} L{cx+60} {cy+110} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-60}" r="46" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-16}" cy="{cy-64}" r="6" fill="{BLK}"/><circle cx="{cx+16}" cy="{cy-64}" r="6" fill="{BLK}"/>')
    return grp(cx, cy, s, g)


def kaisha(cx, cy, s=1.0, col=BLU):
    g = f'<rect x="{cx-80}" y="{cy-110}" width="160" height="220" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(3):
        for c in range(2):
            g += f'<rect x="{cx-52+c*64}" y="{cy-84+r*58}" width="40" height="36" fill="{col}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{cx-18}" y="{cy+74}" width="36" height="36" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def hyo(cx, cy, s=1.0, rot=0.0):
    """源泉徴収票 (a small slip of paper)."""
    g = (f'<rect x="{cx-110}" y="{cy-75}" width="220" height="150" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
         f'<rect x="{cx-110}" y="{cy-75}" width="220" height="46" rx="10" fill="{PNK}" stroke="{BLK}" stroke-width="7"/>'
         + txt(cx, cy - 39, "源泉徴収票", 34, WHT))
    for k in range(2):
        g += f'<line x1="{cx-80}" y1="{cy+5+k*34}" x2="{cx+80}" y2="{cy+5+k*34}" stroke="{GRY}" stroke-width="9" stroke-linecap="round"/>'
    return grp(cx, cy, s, g, rot=rot)


def d0(t, T):
    out = head(t, "年の途中で会社をやめた人", 72, "所得税がもどるかも", 100)
    t1 = 0.12 * T
    for k in range(12):
        r, c = divmod(k, 6)
        x, y = 110 + c * 146, 548 + r * 104
        tk = t1 + k * 0.1
        work = k < 8
        on = work and t > tk
        b = 1 + 0.2 * max(0, 1 - abs(t - tk - 0.05) / 0.08) if work else 1
        dash = '' if work else ' stroke-dasharray="12 9"'
        g = (f'<rect x="{x}" y="{y}" width="130" height="88" rx="12" fill="{PNK if on else WHT}" stroke="{BLK if work else GRY}" stroke-width="6"{dash}/>'
             + txt(x + 65, y + 60, f"{k+1}月", 44, WHT if on else GRY))
        out += grp(x + 65, y + 44, b, g)
    t2 = t1 + 0.9
    out += grp(694, 696, pop(t, t2), pill(694, 696, "ここで退職", 44, 300, BLK))
    # tax monster gives coins back to the wallet
    out += monster(240, 890, RED, t, 0.55 * pop(t, 0.3), chomp=False)
    out += grp(820, 880, 1.15 * pop(t, 0.3), icon("wallet", 755, 800))
    t3 = 0.55 * T
    if t > t3:
        cyc = ((t - t3) % 0.9) / 0.9
        out += coin(340 + 400 * cyc, 915 - 50 * math.sin(cyc * math.pi), 34)
    out += grp(540, 800, pop(t, t3), txt(540, 808, "もどる？", 54, PNK))
    return out


def d1(t, T):
    out = head(t, "会社員の所得税は", 80, "年末調整で精算", 110)
    t0, t1 = 0.06 * T, 0.22 * T
    out += grp(300, 566, pop(t, t0, 0.3), txt(120, 582, "毎月引かれた分の合計", 42, BLK, "start"))
    out += hbar(120, 598, 700 * prog(t, t0 + 0.15, 0.6), RED, h=64)
    out += grp(300, 706, pop(t, t1, 0.3), txt(120, 722, "1年分の正しい税額", 42, BLK, "start"))
    out += hbar(120, 738, 540 * prog(t, t1 + 0.15, 0.6), BLK, h=64)
    tq = 0.36 * T
    if t > tq:
        bl = 0.55 + 0.45 * abs(math.sin(t * 7))
        out += f'<rect x="660" y="738" width="160" height="64" rx="8" fill="{PNK}" opacity="{bl:.2f}" stroke="{BLK}" stroke-width="6" stroke-dasharray="12 8"/>'
    out += grp(900, 770, pop(t, tq), txt(900, 786, "差", 60, PNK))
    # the year-end adjustment card gets crossed out when you leave mid-year
    t2 = 0.55 * T
    out += grp(330, 910, pop(t, 0.3), card(120, 850, 420, 120, txt(330, 932, "年末調整", 64, BLK)))
    out += grp(330, 910, pop(t, t2), batsu(330, 910, 56, 20))
    out += grp(770, 910, pop(t, t2 + 0.25), pill(770, 910, "やめたまま", 46, 340, RED))
    return out


def d2(t, T):
    out = head(t, "払いすぎた分は", 80, "確定申告でもどる", 104)
    out += person(200, 690, BLU, 0.9 * pop(t, 0.2))
    out += kaisha(860, 680, 0.95 * pop(t, 0.3), GRN)
    out += grp(860, 560, pop(t, 0.4), pill(860, 560, "税務署", 40, 200))
    cyc = (t % 1.8) / 1.8
    if cyc < 0.5:
        p = cyc / 0.5
        g = (f'<rect x="-50" y="-64" width="100" height="128" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>' + txt(0, 14, "申告", 36, BLK))
        out += f'<g transform="translate({320+400*p:.1f},{680-50*math.sin(p*math.pi):.1f}) rotate({8*math.sin(p*6):.1f})">{g}</g>'
    else:
        p = (cyc - 0.5) / 0.5
        out += coin(720 - 400 * p, 720 - 50 * math.sin(p * math.pi), 40)
    # five years to file
    t1 = 0.5 * T
    for k in range(5):
        tk = t1 + k * 0.22
        x = 130 + k * 168
        on = t > tk
        g = f'<rect x="{x}" y="862" width="150" height="100" rx="12" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="6"/>' + txt(x + 75, 930, f"{k+1}年", 48, WHT if on else GRY)
        out += grp(x + 75, 912, 1 + 0.2 * max(0, 1 - abs(t - tk - 0.05) / 0.08), g)
    out += grp(540, 822, pop(t, t1), txt(540, 836, "次の年の1月1日から", 42, BLK))
    return out


def d3(t, T):
    out = head(t, "申告で使うのは", 80, "源泉徴収票", 130)
    out += kaisha(850, 690, 0.95 * pop(t, 0.2))
    out += person(200, 700, BLU, 0.9 * pop(t, 0.3))
    out += grp(850, 560, pop(t, 0.3), pill(850, 560, "やめた会社", 38, 260))
    t1 = 0.35 * T
    p = prog(t, t1, 0.9)
    out += hyo(700 - 270 * p, 700 - 60 * math.sin(p * math.pi), pop(t, t1 - 0.2), rot=-8 * math.sin(p * math.pi))
    # 30 day dots
    t2 = 0.5 * T
    for k in range(30):
        on = t > t2 + k * 0.04
        out += f'<circle cx="{135+k*28}" cy="868" r="10" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="4"/>'
    out += grp(540, 945, pop(t, t2 + 0.6), pill(540, 945, "やめた日から1か月以内", 46, 620, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし引かれた税が", 80, "0円ならもどらない", 100)
    t1 = 0.12 * T
    inner = (f'<rect x="110" y="560" width="400" height="62" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(310, 604, "源泉徴収票", 40, WHT)
             + txt(310, 676, "源泉徴収税額", 40, BLK) + f'<rect x="170" y="700" width="280" height="110" rx="12" fill="{YEL}" stroke="{BLK}" stroke-width="6"/>')
    out += grp(310, 700, pop(t, t1), card(110, 560, 400, 280, inner))
    out += grp(310, 755, pop(t, t1 + 0.4), txt(310, 790, "0円", 96, RED))
    out += grp(310, 905, pop(t, t1 + 0.8), pill(310, 905, "もどるお金なし", 42, 380, RED))
    # re-employed in the same year: the new company does the adjustment
    t2 = 0.52 * T
    out += kaisha(640, 700, 0.6 * pop(t, t2), GRY)
    out += kaisha(900, 700, 0.6 * pop(t, t2 + 0.1), GRN)
    p = prog(t, t2 + 0.4, 0.9)
    out += person(640 + 260 * p, 800 - 30 * abs(math.sin(p * math.pi * 3)), BLU, 0.42 * pop(t, t2 + 0.2))
    out += grp(900, 590, pop(t, t2 + 1.2), maru(900, 590, 30, 12))
    out += grp(770, 905, pop(t, t2 + 0.5), pill(770, 905, "再就職→新しい会社で", 38, 440, GRN))
    return out


def d5(t, T):
    out = head(t, "会社をやめた年は", 80, "源泉徴収票をチェック", 90)
    out += hyo(430, 700 - 10 * abs(math.sin(t * 5)), 1.5 * pop(t, 0.2), rot=-4)
    mx, my = 520 + 110 * math.sin(t * 2.2), 720 + 20 * math.cos(t * 2.2)
    lens = (f'<line x1="{mx+50:.1f}" y1="{my+50:.1f}" x2="{mx+112:.1f}" y2="{my+112:.1f}" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>'
            f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="66" fill="{WHT}" fill-opacity="0.35" stroke="{BLK}" stroke-width="14"/>')
    out += grp(mx, my, pop(t, 0.4), lens)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["年の途中で会社をやめた人。", "所得税が、もどるかも。"], cap="所得税がもどるかも", note="※やめた年に再就職しなかった場合", draw=d0,
         sfx=[(0.0, "whoosh")] + [(f"f0.12+{k*0.2:.2f}", "tick") for k in range(4)] + [("f0.12+0.9", "pop"), ("f0.55", "ding")]),
    dict(narr=["会社員の所得税は、年末調整で精算。", "やめたままだと、それがありません。"], cap="年末調整を受けられない", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.06", "tick"), ("f0.22", "tick"), ("f0.36", "pop"), ("f0.55", "drop")]),
    dict(narr=["払いすぎは、確定申告でもどります。", "次の年の1月1日から、5年間。"], cap="1月1日から5年間", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop")] + [(f"f0.5+{k*0.22:.2f}", "tick") for k in range(5)] + [("f0.5+1.2", "ding")]),
    dict(narr=["使うのは、源泉徴収票。", "やめて1か月以内に、会社がわたす決まり。"], cap="退職後1か月以内にもらう", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.35", "swish"), ("f0.5+0.6", "ding")]),
    dict(narr=["ただし、引かれた税がゼロ円なら、もどりません。", "年内に再就職したら、新しい会社で精算。"], cap="もどらない人もいる", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.12+0.4", "drop"), ("f0.52", "pop"), ("f0.52+1.2", "ding")]),
    dict(narr=["やめた年は、源泉徴収票をチェック。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v135_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v135_chutotaishoku.mp4")
