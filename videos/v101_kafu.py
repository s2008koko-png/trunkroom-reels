"""#101 寡婦控除 — 令和2年分以後：所得から27万円。その年の12月31日の現況で「ひとり親」に該当せず、次のいずれかに当てはまる人。
(1) 夫と離婚した後婚姻をしておらず、扶養親族がいる人で、合計所得金額が500万円以下の人
(2) 夫と死別した後婚姻をしていない人、または夫の生死が明らかでない一定の人で、合計所得金額が500万円以下の人
    （この場合は扶養親族の要件なし）
納税者と事実上婚姻関係と同様の事情にあると認められる一定の人がいる場合は対象外。「夫」は民法上の婚姻関係。
［令和8年4月1日現在法令等］
Sources (fetched 2026-12-14):
国税庁 No.1170 寡婦控除
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1170.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN, TEAL = "#FFD9B0", "#17A2A2"


def woman(cx, cy, s=1.0, col=TEAL):
    """Person with bob hair, ~210 wide, ~310 tall; cy = centre of the head."""
    g = (f'<path d="M{cx-86} {cy+40} Q{cx-104} {cy-96} {cx} {cy-92} Q{cx+104} {cy-96} {cx+86} {cy+40} Z" fill="{BLK}"/>'
         f'<path d="M{cx-100} {cy+230} L{cx-100} {cy+150} Q{cx-100} {cy+70} {cx} {cy+66} Q{cx+100} {cy+70} {cx+100} {cy+150} L{cx+100} {cy+230} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="68" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-68} {cy-6} Q{cx-40} {cy-70} {cx+68} {cy-20} Q{cx+50} {cy-74} {cx} {cy-72} Q{cx-60} {cy-74} {cx-68} {cy-6} Z" fill="{BLK}"/>'
         f'<circle cx="{cx-24}" cy="{cy+10}" r="8" fill="{BLK}"/><circle cx="{cx+24}" cy="{cy+10}" r="8" fill="{BLK}"/>'
         f'<path d="M{cx-22} {cy+34} Q{cx} {cy+54} {cx+22} {cy+34}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>')
    return grp(cx, cy + 80, s, g)


def stamp(cx, cy, text, size=76, w=440, col=PNK):
    h = size * 1.7
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="16" fill="{WHT}" stroke="{col}" stroke-width="12"/>'
            + txt(cx, cy + size * 0.36, text, size, col))


def check(cx, cy, p, r=34):
    """Green circle with a tick drawn by progress p (0..1)."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
    a, b, c = (cx - 16, cy + 2), (cx - 4, cy + 14), (cx + 18, cy - 12)
    q1, q2 = clamp(p * 2), clamp(p * 2 - 1)
    if q1 > 0:
        g += f'<line x1="{a[0]}" y1="{a[1]}" x2="{a[0]+(b[0]-a[0])*q1:.1f}" y2="{a[1]+(b[1]-a[1])*q1:.1f}" stroke="{WHT}" stroke-width="10" stroke-linecap="round"/>'
    if q2 > 0:
        g += f'<line x1="{b[0]}" y1="{b[1]}" x2="{b[0]+(c[0]-b[0])*q2:.1f}" y2="{b[1]+(c[1]-b[1])*q2:.1f}" stroke="{WHT}" stroke-width="10" stroke-linecap="round"/>'
    return g


def row(t, t0, y, text, hi=False):
    """Checklist row: white bar with text + tick, x 400..980."""
    g = (f'<rect x="400" y="{y-52}" width="580" height="104" rx="20" fill="{WHT}" stroke="{PNK if hi else BLK}" stroke-width="{12 if hi else 8}"/>'
         + txt(500, y + 17, text, 46, BLK, "start") + check(450, y, prog(t, t0 + 0.25, 0.35)))
    return grp(690, y, pop(t, t0, 0.3), g)


def calendar(cx, cy, day, s=1.0, rot=0.0):
    g = (f'<rect x="{cx-150}" y="{cy-170}" width="300" height="340" rx="22" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-150} {cy-80} L{cx-150} {cy-148} Q{cx-150} {cy-170} {cx-128} {cy-170} L{cx+128} {cy-170} Q{cx+150} {cy-170} {cx+150} {cy-148} L{cx+150} {cy-80} Z" fill="{PNK}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         + txt(cx, cy - 100, "12月", 60, WHT) + txt(cx, cy + 110, str(day), 170, BLK))
    for dx in (-80, 80):
        g += f'<rect x="{cx+dx-11}" y="{cy-196}" width="22" height="56" rx="11" fill="{BLK}"/>'
    return grp(cx, cy, s, g, rot=rot)


def d0(t, T):
    out = head(t, "夫と死別・離婚した人", 84, "所得から27万円引ける", 92)
    out += woman(230, 640 - 8 * abs(math.sin(t * 5)), pop(t, 0.15))
    # income block; a slice slides off to the right
    ts = 0.45 * T
    p = prog(t, ts, 0.8)
    out += grp(600, 700, pop(t, 0.25), f'<rect x="420" y="620" width="{360}" height="160" rx="14" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>' + txt(600, 728, "所得", 80, BLK))
    sx = 780 + 30 * p
    out += grp(sx + 80, 700, pop(t, 0.25), f'<rect x="{sx:.1f}" y="{620-40*p:.1f}" width="150" height="160" rx="14" fill="{PNK if p > 0.05 else GLD}" stroke="{BLK}" stroke-width="8"/>', rot=10 * p)
    out += grp(690, 900, pop(t, ts + 0.3) * (1 + 0.03 * math.sin(t * 8)), stamp(690, 900, "−27万円", 92, 480), rot=-4)
    return out


def d1(t, T):
    out = head(t, "夫と死別した人は", 96, "所得500万円以下が条件", 86)
    out += woman(220, 660 - 8 * abs(math.sin(t * 5)), 0.85 * pop(t, 0.15))
    out += row(t, 0.2 * T, 620, "再婚していない")
    out += row(t, 0.55 * T, 760, "所得500万円以下", hi=True)
    out += grp(690, 920, pop(t, 0.55 * T + 0.6) * (1 + 0.03 * math.sin(t * 8)), pill(690, 920, "扶養親族がいなくてもOK", 40, 560))
    return out


def d2(t, T):
    out = head(t, "離婚の場合は", 100, "扶養親族がいること", 96)
    out += woman(190, 640 - 8 * abs(math.sin(t * 5)), 0.7 * pop(t, 0.15))
    to = 0.5 * T
    out += grp(215, 920, pop(t, to), grp(215, 920, 0.8, icon("old", 150, 842)))
    out += row(t, 0.1 * T, 600, "再婚していない")
    out += row(t, 0.28 * T, 730, "所得500万円以下")
    out += row(t, to, 860, "扶養親族がいる", hi=True)
    out += grp(690, 960, pop(t, to + 0.5), txt(690, 975, "※親など 養っている家族", 36, BLK))
    return out


def d3(t, T):
    out = head(t, "ただしひとり親の人は", 84, "ひとり親控除のほう", 96)
    for k, (x, lab, col) in enumerate(((120, "寡婦控除", TEAL), (600, "ひとり親控除", PNK))):
        out += grp(x + 180, 640, pop(t, 0.15 + k * 0.15), card(x, 570, 360, 140, txt(x + 180, 662, lab, 52, col)))
    tm = 0.3 * T
    p = prog(t, tm, 1.0)
    x = 300 + 480 * p
    out += woman(x, 790 - 6 * abs(math.sin(t * 6)), 0.5 * pop(t, 0.2))
    out += grp(x + 90, 880, pop(t, 0.3), f'<circle cx="{x+90:.1f}" cy="850" r="30" fill="{SKIN}" stroke="{BLK}" stroke-width="6"/><rect x="{x+62:.1f}" y="876" width="56" height="54" rx="18" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>')
    out += grp(540, 640, pop(t, tm, 0.3), txt(540, 668, "→", 80, BLK))
    out += grp(400, 960, pop(t, 0.68 * T), pill(400, 960, "事実婚の相手がいる人は対象外", 38, 620))
    return out


def d4(t, T):
    out = head(t, "判定のタイミングは", 92, "その年の12月31日", 104)
    days = [28, 29, 30, 31]
    step = 0.5 * T / 4
    k = min(3, int(max(0, t - 0.3) / step))
    ph = clamp(((t - 0.3) - k * step) / 0.2)
    out += calendar(540, 770, days[k], pop(t, 0.15) * (0.9 + 0.1 * ph) * (1 + (0.04 * math.sin(t * 8) if k == 3 else 0)), rot=-6 * (1 - ph))
    tl = 0.3 + 3 * step + 0.3
    out += grp(250, 760, pop(t, tl), pill(250, 760, "この日の", 44, 240, BLK))
    out += grp(835, 760, pop(t, tl + 0.15), pill(835, 760, "状況で", 44, 220, BLK))
    return out


def d5(t, T):
    out = head(t, "当てはまるか", 100, "条件を確かめよう", 108)
    out += woman(280, 610 - 14 * abs(math.sin(t * 6)), 0.7 * pop(t, 0.2))
    out += calendar(560, 690, 31, 0.5 * pop(t, 0.3), rot=5)
    out += grp(810, 690, pop(t, 0.4), stamp(810, 690 - 10 * abs(math.sin(t * 6 + 1)), "27万円", 60, 280), rot=-6)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["夫と死別や離婚をした女性は、所得から27万円を引ける場合があります。"], cap="寡婦控除（かふこうじょ）", csize=56, note="※ひとり親に当てはまる人を除く", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "swish"), ("f0.45+0.3", "ding")]),
    dict(narr=["夫と死別して、再婚していない人。", "合計所得が500万円以下なら対象です。"], cap="死別：所得500万円以下", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.2", "tick"), ("f0.55", "tick"), ("f0.55+0.6", "ding")]),
    dict(narr=["離婚の場合は、条件がもうひとつ。", "扶養している親族がいることです。"], cap="離婚：扶養親族も必要", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.28", "tick"), ("f0.5", "pop"), ("f0.5+0.3", "ding")]),
    dict(narr=["ただし、ひとり親に当てはまる人は、ひとり親控除のほうになります。", "事実婚の相手がいる人は対象外。"], cap="ひとり親は別の控除", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.3", "swish"), ("f0.68", "drop")]),
    dict(narr=["判定は、その年の12月31日の状況で決まります。"], cap="12月31日の現況で判定", draw=d4,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), ("f0.125+0.3", "tick"), ("f0.25+0.3", "tick"), ("f0.375+0.3", "ding")]),
    dict(narr=["当てはまるか、条件を確かめましょう。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v101_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v101_kafu.mp4")
