"""#057 フリマで売ったお金と税金 — 生活用動産の譲渡は非課税。
国税庁 No.3105（令和8年4月1日現在法令等）「所得税の課税されない譲渡所得」:
(1) 生活用動産の譲渡による所得＝家具、じゅう器、通勤用の自動車、衣服などの生活に通常必要な動産の譲渡による所得。
ただし、貴金属や宝石、書画、骨とうなどで、1個または1組の価額が30万円を超えるものの譲渡による所得は除く。
また、資産を相当の期間にわたり継続的に譲渡している場合の所得は、譲渡所得ではなく事業所得または雑所得。
Sources (fetched 2026-11-30): 国税庁 No.3105 譲渡所得の対象となる資産と課税方法
https://www.nta.go.jp/taxes/shiraberu/taxanswer/joto/3105.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SK = f'stroke="{BLK}" stroke-width="8" stroke-linejoin="round"'


def shirt(cx, cy, s=1.0, col=BLU, rot=0.0):
    """Original T-shirt, about 220 wide."""
    p = [(-50, -90), (-110, -50), (-80, 0), (-55, -18), (-55, 95), (55, 95), (55, -18), (80, 0), (110, -50), (50, -90), (25, -70), (-25, -70)]
    pts = " ".join(f"{cx+x},{cy+y}" for x, y in p)
    return grp(cx, cy, s, f'<polygon points="{pts}" fill="{col}" {SK}/>', rot=rot)


def sofa(cx, cy, s=1.0, col=RED):
    b = (f'<rect x="{cx-85}" y="{cy-70}" width="170" height="90" rx="22" fill="{col}" {SK}/>'
         f'<rect x="{cx-110}" y="{cy-20}" width="50" height="90" rx="18" fill="{col}" {SK}/><rect x="{cx+60}" y="{cy-20}" width="50" height="90" rx="18" fill="{col}" {SK}/>'
         f'<rect x="{cx-70}" y="{cy+5}" width="140" height="60" rx="12" fill="{WHT}" {SK}/>')
    return grp(cx, cy, s, b)


def cup(cx, cy, s=1.0, col=GRN):
    b = (f'<path d="M{cx+50} {cy-30} Q{cx+115} {cy-25} {cx+105} {cy+15} Q{cx+95} {cy+45} {cx+40} {cy+40}" fill="none" stroke="{BLK}" stroke-width="14" stroke-linecap="round"/>'
         f'<polygon points="{cx-75},{cy-60} {cx+65},{cy-60} {cx+48},{cy+75} {cx-58},{cy+75}" fill="{col}" {SK}/>')
    return grp(cx, cy, s, b)


def car(cx, cy, s=1.0, col=GLD):
    b = (f'<polygon points="{cx-60},{cy-20} {cx-35},{cy-70} {cx+45},{cy-70} {cx+70},{cy-20}" fill="{WHT}" {SK}/>'
         f'<rect x="{cx-110}" y="{cy-20}" width="220" height="70" rx="20" fill="{col}" {SK}/>'
         f'<circle cx="{cx-60}" cy="{cy+52}" r="26" fill="{BLK}"/><circle cx="{cx+60}" cy="{cy+52}" r="26" fill="{BLK}"/>'
         f'<circle cx="{cx-60}" cy="{cy+52}" r="9" fill="{WHT}"/><circle cx="{cx+60}" cy="{cy+52}" r="9" fill="{WHT}"/>')
    return grp(cx, cy, s, b)


def gem(cx, cy, s=1.0, col="#7FD6FF"):
    b = (f'<polygon points="{cx-110},{cy-30} {cx-60},{cy-90} {cx+60},{cy-90} {cx+110},{cy-30} {cx},{cy+110}" fill="{col}" {SK}/>'
         f'<polyline points="{cx-110},{cy-30} {cx+110},{cy-30}" fill="none" stroke="{BLK}" stroke-width="6"/>'
         f'<polyline points="{cx-60},{cy-90} {cx-35},{cy-30} {cx},{cy+110} {cx+35},{cy-30} {cx+60},{cy-90}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>')
    return grp(cx, cy, s, b)


def box(cx, cy, s=1.0):
    b = (f'<rect x="{cx-55}" y="{cy-50}" width="110" height="100" rx="8" fill="#D9A066" {SK}/>'
         f'<rect x="{cx-12}" y="{cy-50}" width="24" height="100" fill="{WHT}" opacity="0.8"/>')
    return grp(cx, cy, s, b)


def check(cx, cy, s):
    return grp(cx, cy, s, f'<circle cx="{cx}" cy="{cy}" r="34" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
               f'<polyline points="{cx-16},{cy} {cx-4},{cy+13} {cx+17},{cy-12}" fill="none" stroke="{WHT}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')


def d0(t, T):
    out = head(t, "フリマで売ったお金", 90, "税金はかかる？", 110)
    t0 = 0.35 * T
    p = prog(t, t0, 0.7)
    out += shirt(250, 720 - 8 * math.sin(t * 4), 1.15, BLU, rot=-6 + 4 * math.sin(t * 3))
    out += grp(250, 900, 1, pill(250, 915, "いらない服", 46, 300))
    out += grp(480, 720, pop(t, 0.2), f'<polygon points="420,690 500,690 500,660 560,720 500,780 500,750 420,750" fill="{BLK}"/>')
    for k in range(3):
        s = pop(t, t0 + k * 0.2)
        out += grp(690 + k * 60, 700, s, coin(690 + k * 60, 720 - 40 * k * p, 58))
    out += grp(750, 900, pop(t, t0 + 0.6), pill(750, 915, "売れた！", 46, 260, PNK))
    out += grp(920, 580, pop(t, 0.7 * T), txt(920, 620, "？", 120, PNK), rot=12 * math.sin(t * 6))
    return out


def d1(t, T):
    out = head(t, "服や家具など", 100, "生活の物は非課税", 104)
    items = [(shirt, "服", BLU, 100, 545), (sofa, "家具", RED, 560, 545), (cup, "食器", GRN, 100, 775), (car, "通勤の車", GLD, 560, 775)]
    for k, (fn, lab, col, x, y) in enumerate(items):
        t0 = 0.12 * T + k * 0.3
        inner = fn(x + 110, y + 102, 0.62, col) + txt(x + 290, y + 128, lab, 50 if len(lab) > 2 else 72)
        out += grp(x + 210, y + 102, pop(t, t0), card(x, y, 420, 205, inner))
        out += check(x + 385, y + 36, pop(t, 0.55 * T + k * 0.2))
    return out


def d2(t, T):
    out = head(t, "例外は", 76, "1個30万円超", 130)
    t0 = 0.4 * T
    p = prog(t, t0, 1.0)
    out += gem(280, 700 - 10 * math.sin(t * 3), 1.05 * pop(t, 0.15))
    for k in range(3):  # sparkle
        a = t * 2 + k * 2.1
        out += grp(280, 700, pop(t, 0.5 + k * 0.2), txt(280 + 170 * math.cos(a), 690 + 120 * math.sin(a), "✦", 44, WHT))
    val = int(round(30 * p))
    done = p >= 1
    out += grp(280, 920, pop(t, t0 - 0.2), txt(280, 945, f"{val}万円" + ("超" if done else ""), 84, PNK if done else BLK))
    for k, lab in enumerate(("貴金属", "宝石", "書画", "骨とう")):
        out += grp(740, 590 + k * 112, pop(t, 0.1 * T + k * 0.25), pill(740, 590 + k * 112, lab, 50, 320, PNK if done else BLK))
    return out


def d3(t, T):
    out = head(t, "売りつづけると", 100, "商売のあつかい", 110)
    for k in range(5):  # boxes on a belt, moving right forever
        x = 110 + ((t * 170 + k * 130) % 650)
        op = clamp((760 - x) / 60) * clamp((x - 110) / 40)
        out += grp(x, 730, 1, box(x, 730), op=op)
    out += f'<rect x="100" y="790" width="640" height="26" rx="13" fill="{BLK}"/>'
    for k in range(7):
        x = 120 + ((t * 170 + k * 95) % 610)
        out += f'<circle cx="{x:.1f}" cy="803" r="7" fill="{YEL}"/>'
    out += monster(860, 720 - 10 * abs(math.sin(t * 5)), RED, t, 0.8 * pop(t, 0.3 * T))
    out += grp(420, 930, pop(t, 0.55 * T), pill(420, 930, "事業所得・雑所得", 54, 600, PNK))
    out += grp(300, 590, pop(t, 0.15), pill(300, 590, "くり返し売る", 46, 360))
    return out


def d4(t, T):
    out = head(t, "ふだん使う物を", 100, "売るだけなら非課税", 96)
    for k, (fn, cx, col) in enumerate(((shirt, 250, BLU), (sofa, 540, RED), (cup, 830, GRN))):
        cy = 690 - 28 * abs(math.sin(t * 6 + k * 0.9))
        out += fn(cx, cy, 0.85 * pop(t, 0.2 + k * 0.15), col)
    return out + follow(t, 0.45 * T)


SRC = "※国税庁 No.3105（令和8年4月1日現在）"
SCENES = [
    dict(narr=["おおそうじで出た服を、フリマで売った。", "そのお金に、税金はかかる？"], cap="売ったお金に税金？", draw=d0,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.35", "ding"), ("f0.7", "pop")]),
    dict(narr=["服や家具など、生活で使う物を売ったお金に、所得税はかかりません。"], cap="生活で使う物は非課税", note="※家具・衣服・通勤用の自動車など", draw=d1,
         sfx=[(0.0, "whoosh")] + [(f"f0.12+{k*0.3:.2f}", "pop") for k in range(4)] + [("f0.55", "ding")]),
    dict(narr=["例外は、宝石や貴金属、こっとうなど。", "1個30万円をこえる物は、税金の対象です。"], cap="1個30万円超は対象", note="※1個または1組の価額が30万円超", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "drop"), ("f0.4+1.0", "ding")]),
    dict(narr=["もう1つ。長いあいだ、くり返し売りつづける場合。", "商売のもうけとして、税金の対象になります。"], cap="くり返し売ると対象", note="※事業所得または雑所得になります", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "pop"), ("f0.55", "chomp")]),
    dict(narr=["家で使っていた物を売るだけなら、ふつうは税金なし。", "フォローして学ぼう。"], cap="フォローして学ぼう", note=SRC, draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v057_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v057_furima.mp4")
