"""#060 年末調整のあとに変わったら — やり直し（再調整）は翌年1月末まで / しないときは確定申告.
Sources (fetched 2026-12-01):
  国税庁 No.2671 年末調整の後に扶養親族等の人数が異動したとき https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2671.htm
  国税庁 令和8年分 年末調整のしかた（年末調整後の再調整）https://www.nta.go.jp/publication/pamph/gensen/nencho2026/pdf/112.pdf
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def cal(cx, cy, top, day, s=1.0, col=RED):
    """Calendar page 260x280 centred on (cx, cy)."""
    c = (f'<rect x="{cx-130}" y="{cy-140}" width="260" height="280" rx="22" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-126} {cy-60} L{cx-126} {cy-118} Q{cx-126} {cy-136} {cx-108} {cy-136} L{cx+108} {cy-136} Q{cx+126} {cy-136} {cx+126} {cy-118} L{cx+126} {cy-60} Z" fill="{col}"/>'
         f'<line x1="{cx-130}" y1="{cy-60}" x2="{cx+130}" y2="{cy-60}" stroke="{BLK}" stroke-width="8"/>'
         + txt(cx, cy - 78, top, 54, WHT) + txt(cx, cy + 100, day, 150, BLK))
    return grp(cx, cy, s, c)


def person(cx, cy, col, s=1.0, op=1.0):
    p = (f'<path d="M{cx-58} {cy+95} Q{cx-58} {cy-18} {cx} {cy-18} Q{cx+58} {cy-18} {cx+58} {cy+95} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-62}" r="42" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-14}" cy="{cy-66}" r="5" fill="{BLK}"/><circle cx="{cx+14}" cy="{cy-66}" r="5" fill="{BLK}"/>')
    return grp(cx, cy, s, p, op=op)


def redo(cx, cy, r, t, col=PNK, s=1.0):
    """Spinning 'do it again' arrow."""
    ex, ey = cx + 0.5 * r, cy - 0.866 * r
    tip = (ex + 0.866 * r * 0.55, ey + 0.5 * r * 0.55)
    a = (ex + 0.5 * r * 0.38, ey - 0.866 * r * 0.38)
    b = (ex - 0.5 * r * 0.38, ey + 0.866 * r * 0.38)
    g = (f'<path d="M{cx+r} {cy} A{r} {r} 0 1 1 {ex:.1f} {ey:.1f}" fill="none" stroke="{col}" stroke-width="{r*0.26:.0f}" stroke-linecap="round"/>'
         f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="{col}"/>')
    return grp(cx, cy, s, g, rot=(t * 140) % 360)


def paper(x, y, title):
    lines = "".join(f'<line x1="{x+30}" y1="{y+110+k*44}" x2="{x+210}" y2="{y+110+k*44}" stroke="{BLK}" stroke-width="7" stroke-linecap="round" opacity="0.3"/>' for k in range(4))
    return card(x, y, 240, 300, txt(x + 120, y + 66, title, 44) + lines)


def d0(t, T):
    out = head(t, "控除が決まるのは", 80, "12月31日", 130)
    for k, day in enumerate(("29", "30")):
        out += cal(250 + k * 150, 760, "12月", day, 0.55 * pop(t, 0.3 + k * 0.35))
    s = pop(t, 1.0) * (1 + 0.04 * math.sin(t * 8))
    out += cal(700, 760, "12月", "31", 1.25 * s)
    return out + grp(280, 930, pop(t, 0.5 * T), pill(280, 930, "そのあと変わったら？", 38, 440, PNK))


def d1(t, T):
    out = head(t, "家族がふえたら", 80, "やり直しできる", 110)
    for k, col in enumerate((BLU, GRN)):
        out += person(190 + k * 150, 760, col, pop(t, 0.2 + k * 0.15))
    t0 = 0.3 * T
    out += person(490, 760 - 18 * abs(math.sin(t * 6)), PNK, pop(t, t0))
    out += grp(490, 600, pop(t, t0 + 0.2), pill(490, 600, "＋1", 50, 150, PNK))
    out += redo(800, 740, 95, t, s=pop(t, 0.55 * T))
    return out + grp(800, 930, pop(t, 0.55 * T + 0.2), pill(800, 930, "年末調整をもう一度", 36, 380))


def d2(t, T):
    out = head(t, "あとで払った保険料も", 76, "やり直しできる", 110)
    out += grp(770, 760, pop(t, 0.2), paper(650, 610, "年末調整"))
    for k, lab in enumerate(("生命保険料", "地震保険料")):
        t0 = 0.25 * T + k * 0.5
        x = 250 + 180 * prog(t, t0 + 0.4, 0.7)
        out += grp(x, 660 + k * 130, pop(t, t0), pill(x, 660 + k * 130, lab, 42, 300, GRN if k == 0 else BLU))
    return out + redo(770, 800, 60, t, s=pop(t, 0.65 * T))


def d3(t, T):
    out = head(t, "やり直しの期限は", 80, "翌年1月末まで", 110)
    p = prog(t, 0.4, 0.5 * T)
    out += f'<line x1="150" y1="900" x2="930" y2="900" stroke="{BLK}" stroke-width="10" stroke-linecap="round" opacity="0.3"/>'
    out += f'<line x1="150" y1="900" x2="{150+780*p:.1f}" y2="900" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>'
    out += coin(150 + 780 * p, 900, 34)
    out += cal(230, 700, "12月", "31", 0.7 * pop(t, 0.2), BLK)
    out += cal(820, 690, "1月", "31", 0.95 * pop(t, 0.4 + 0.5 * T) * (1 + 0.03 * math.sin(t * 9)))
    return out + grp(520, 700, pop(t, 0.3 * T), pill(520, 700, "会社に申告", 40, 250))


def d4(t, T):
    out = head(t, "逆に家族がへったら", 80, "不足分を払う", 120)
    out += person(170, 760, BLU, pop(t, 0.2))
    out += person(320, 760, GRN, pop(t, 0.3), op=1 - 0.8 * prog(t, 0.25 * T, 0.6))
    out += monster(840, 760, RED, t, 0.8 * pop(t, 0.3))
    for k in range(3):
        p = prog(t, 0.5 * T + k * 0.35, 0.7)
        if 0 < p < 1:
            out += coin(450 + 300 * p, 780 - 120 * math.sin(p * math.pi), 40)
    return out + grp(245, 930, pop(t, 0.25 * T + 0.3), pill(245, 930, "控除がへる", 40, 260))


def d5(t, T):
    out = head(t, "やり直さないときは", 80, "確定申告でもどる", 100)
    out += grp(215, 700, pop(t, 0.2), paper(95, 550, "確定申告"))
    out += grp(865, 700, pop(t, 0.3), icon("wallet", 800, 630))
    for k in range(3):
        p = prog(t, 0.2 * T + k * 0.4, 0.8)
        if 0 < p < 1:
            out += coin(360 + 420 * p, 720 - 110 * math.sin(p * math.pi), 40)
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["控除は、12月31日のようすで決まります。", "年末調整のあとに変わったら？"], cap="年末調整のあとに変わったら", csize=58, draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), (0.65, "tick"), (1.0, "ding"), ("f0.5", "pop")]),
    dict(narr=["年内に、控除の対象の家族がふえたら、年末調整をやり直せます。"], cap="年末調整はやり直せる", note="※控除対象扶養親族などの数が変わった場合", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.3", "pop"), ("f0.55", "swish")]),
    dict(narr=["年末調整のあと、年内に払った生命保険料なども同じです。"], cap="年内に払った保険料も", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.25", "pop"), ("f0.25+0.5", "pop"), ("f0.65", "swish")]),
    dict(narr=["期限は、源泉徴収票をもらう、つぎの年の1月末まで。"], cap="期限は翌年1月末", draw=d3,
         sfx=[(0.0, "whoosh"), (0.4, "drop"), ("f0.5+0.4", "ding")]),
    dict(narr=["逆に、家族がへったときは、", "足りない税金を、あとで引かれます。"], cap="へったら不足分を徴収", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.25", "drop"), ("f0.5", "tick"), ("f0.5+0.7", "chomp")]),
    dict(narr=["やり直さないときは、確定申告でもどります。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), ("f0.2", "tick"), ("f0.2+0.4", "tick"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v060_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v060_saichosei.mp4")
