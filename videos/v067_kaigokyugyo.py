"""#067 介護休業給付金 — 家族の介護で休むと雇用保険から賃金の67%（同じ家族につき93日・3回まで）。
Source (fetched 2026-12-03): 厚生労働省・ハローワーク「介護休業給付の内容及び支給申請手続について」(PL080801保06)
https://www.mhlw.go.jp/content/11600000/001741883.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN, GRY = "#FFD9B0", "#BBBBBB"


def face(cx, cy, col, hair=BLK, s=1.0, old=False):
    """Simple original round person: shoulders + face. ~150px wide at s=1."""
    g = (f'<path d="M{cx-74} {cy+92} Q{cx-74} {cy+30} {cx} {cy+30} Q{cx+74} {cy+30} {cx+74} {cy+92} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-10}" r="50" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>'
         f'<path d="M{cx-48} {cy-22} Q{cx} {cy-88} {cx+48} {cy-22} Q{cx} {cy-50} {cx-48} {cy-22} Z" fill="{hair}"/>'
         f'<circle cx="{cx-18}" cy="{cy-6}" r="6" fill="{BLK}"/><circle cx="{cx+18}" cy="{cy-6}" r="6" fill="{BLK}"/>'
         f'<path d="M{cx-15} {cy+14} Q{cx} {cy+26} {cx+15} {cy+14}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    if old:
        g += (f'<line x1="{cx-32}" y1="{cy+4}" x2="{cx-24}" y2="{cy+10}" stroke="{BLK}" stroke-width="3"/>'
              f'<line x1="{cx+32}" y1="{cy+4}" x2="{cx+24}" y2="{cy+10}" stroke="{BLK}" stroke-width="3"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "介護で仕事を休んでも", 80, "給料の67%が出る", 104)
    p = prog(t, 0.3 * T, 1.2)
    r, cx, cy = 150, 320, 765
    c = 2 * math.pi * r
    ring = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLK}" stroke-width="76"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{WHT}" stroke-width="60"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{PNK}" stroke-width="60" stroke-dasharray="{c*0.67*p:.1f} {c:.1f}" transform="rotate(-90 {cx} {cy})"/>')
    out += grp(cx, cy, pop(t, 0.15), ring + txt(cx, cy + 26, "給料", 70))
    return out + grp(760, 760, pop(t, 0.25), txt(760, 830, f"{int(round(67*p))}%", 190, PNK if p >= 1 else BLK))


def d1(t, T):
    out = head(t, "お金を出すのは", 84, "雇用保険", 130)
    box = (card(110, 640, 330, 250) + f'<rect x="110" y="640" width="330" height="76" rx="20" fill="{GRN}" stroke="{BLK}" stroke-width="8"/>'
           + txt(275, 696, "雇用保険", 50, WHT) + coin(205, 810, 40) + coin(275, 810, 40) + coin(345, 810, 40))
    out += grp(275, 765, pop(t, 0.2), box)
    out += face(830, 760, BLU, s=1.25 * pop(t, 0.35)) + grp(830, 935, pop(t, 0.5), pill(830, 935, "休む人", 44, 220))
    for k in range(3):
        p = clamp((t - 0.35 * T - k * 0.45) / 0.8)
        if 0 < p < 1:
            out += coin(440 + 300 * p, 760 - 130 * math.sin(math.pi * p), 40)
    return out


def d2(t, T):
    out = head(t, "対象になる家族は", 84, "親・配偶者・子など", 96)
    ppl = [("配偶者", PNK, BLK, False), ("父母", BLU, "#999999", True), ("子", GRN, "#6B3F1D", False),
           ("祖父母", "#8E5BFF", "#DDDDDD", True), ("兄弟姉妹", RED, BLK, False), ("孫", GLD, "#6B3F1D", False)]
    for k, (lab, col, hair, old) in enumerate(ppl):
        cx, cy = 220 + 320 * (k % 3), 620 + 225 * (k // 3)
        t0 = 0.2 + k * 0.42
        out += face(cx, cy - 6 * abs(math.sin(t * 4 + k)), col, hair, 0.82 * pop(t, t0), old)
        out += grp(cx, cy + 112, pop(t, t0 + 0.15), pill(cx, cy + 112, lab, 38, 230))
    return out


def d3(t, T):
    out = head(t, "同じ家族1人につき", 84, "93日・3回まで", 116)
    n = int(93 * clamp((t - 0.3) / (0.6 * T)))
    cols = (PNK, BLU, GRN)
    for r in range(3):
        y = 590 + r * 138
        out += grp(180, y + 10, pop(t, 0.2 + r * 0.6 * T / 3), txt(120, y + 24, f"{r+1}回目", 40, BLK, "start"))
        for c in range(31):
            k = r * 31 + c
            x = 120 + c * 27.2
            out += f'<rect x="{x:.1f}" y="{y+40}" width="23" height="62" rx="5" fill="{cols[r] if k < n else WHT}" stroke="{BLK}" stroke-width="3"/>'
    return out + grp(820, 578, pop(t, 0.3), pill(820, 578, f"{n}日", 44, 220, BLK if n < 93 else PNK))


def d4(t, T):
    out = head(t, "上限と注意もある", 84, "給料が出ると減る", 104)
    p = prog(t, 0.3 * T, 1.6)
    x0, full = 130, 760
    out += grp(300, 600, pop(t, 0.2), txt(x0, 612, "休み中に会社から出る給料", 44, BLK, "start"))
    out += f'<rect x="{x0}" y="635" width="{full}" height="70" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>' + hbar(x0, 635, full * 0.8 * p, GLD, 70)
    out += f'<line x1="{x0+full*0.8}" y1="620" x2="{x0+full*0.8}" y2="720" stroke="{PNK}" stroke-width="8" stroke-dasharray="14 8"/>' + grp(x0 + full * 0.8, 750, pop(t, 0.4), txt(x0 + full * 0.8, 765, "8割", 44, PNK))
    out += grp(220, 820, pop(t, 0.3), txt(x0, 832, "給付金", 44, BLK, "start"))
    out += f'<rect x="{x0}" y="855" width="{full}" height="70" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>' + hbar(x0, 855, full * 0.67 * (1 - p), PNK, 70)
    return out + grp(700, 890, pop(t, 0.3 * T + 1.6), pill(700, 890, "出ない", 54, 240))


def d5(t, T):
    out = head(t, "介護で辞める前に", 84, "まず会社に確認", 116)
    for k, (cx, col, hair, old) in enumerate(((270, BLU, "#999999", True), (540, PNK, BLK, False), (810, GRN, "#DDDDDD", True))):
        out += face(cx, 690 - 22 * abs(math.sin(t * 6 + k * 0.8)), col, hair, 0.95 * pop(t, 0.3 + k * 0.15), old)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["介護で仕事を休んでも、給料のおよそ67パーセントが出ます。"], cap="介護休業給付金", note="※雇用保険の加入者・条件あり", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "swish"), ("f0.3+1.2", "ding")]),
    dict(narr=["雇用保険の、介護休業給付金です。"], cap="雇用保険から出るお金", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.35", "tick"), ("f0.35+0.45", "tick"), ("f0.35+0.9", "tick")]),
    dict(narr=["対象は、配偶者や親、子、祖父母、兄弟姉妹、孫。", "2週間以上の介護が必要なときです。"], cap="2週間以上の介護が必要",
         note="※配偶者の父母もふくむ", draw=d2, sfx=[(0.0, "whoosh")] + [(0.2 + k * 0.42, "pop") for k in range(6)]),
    dict(narr=["同じ家族1人につき、93日分まで。", "3回に分けてもOKです。"], cap="93日分・3回まで", note="※分け方は合計93日の範囲で", draw=d3,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.6+0.3", "ding")]),
    dict(narr=["ただし、上限あり。", "休みの間に給料が8割以上出ると、もらえません。"], cap="1か月の上限366,222円",
         note="※上限は令和9年7月31日までの額", draw=d4, sfx=[(0.0, "whoosh"), ("f0.3", "drop"), ("f0.3+1.6", "pop")]),
    dict(narr=["介護で辞める前に、まず会社に確認を。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), (0.45, "pop"), (0.6, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v067_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v067_kaigokyugyo.mp4")
