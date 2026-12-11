"""#092 休憩時間のルール — 労働基準法第34条：労働時間が6時間を超え8時間以下の場合は少なくとも45分、8時間を超える場合は少なくとも1時間の休憩を、
労働時間の途中に与えなければならない。残業で労働時間が延びて8時間を超えた場合は、途中で休憩の追加が必要。
休憩時間は労働者が権利として労働から離れることが保障されていなければならず、昼休み中の電話・来客対応（昼当番）は労働時間にふくまれ、
会社は別途休憩を与えなければならない。
Sources (fetched 2026-12-11):
厚生労働省 休憩時間は法律で決まっていますか。
  https://www.mhlw.go.jp/bunya/roudoukijun/faq_kijyunhou_13.html
厚生労働省 労働時間・休憩・休日関係（昼当番のQ&A）
  https://www.mhlw.go.jp/bunya/roudoukijun/roudoujouken02/jikan.html
栃木労働局 休憩（第34条）
  https://jsite.mhlw.go.jp/tochigi-roudoukyoku/hourei_seido_tetsuzuki/roudoukijun_keiyaku/roukijou/roukihou_point/kijunhou_kaisetsu/article34.html
長崎労働局 労働法の基礎講座 第15回（休憩）
  https://jsite.mhlw.go.jp/nagasaki-roudoukyoku/content/contents/no15-25042101.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def clock(cx, cy, r, frac, hand):
    """Clock face with a blue sector covering `frac` of the dial and a hand at `hand` (0..1 of a turn)."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{BLK}" stroke-width="10"/>'
    if frac > 0.002:
        a = 2 * math.pi * min(frac, 0.999)
        ex, ey = cx + (r - 12) * math.sin(a), cy - (r - 12) * math.cos(a)
        g += f'<path d="M{cx} {cy} L{cx} {cy-r+12} A{r-12} {r-12} 0 {1 if frac > 0.5 else 0} 1 {ex:.1f} {ey:.1f} Z" fill="{BLU}"/>'
    for k in range(12):
        a = k * math.pi / 6
        g += f'<line x1="{cx+(r-34)*math.sin(a):.1f}" y1="{cy-(r-34)*math.cos(a):.1f}" x2="{cx+(r-16)*math.sin(a):.1f}" y2="{cy-(r-16)*math.cos(a):.1f}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    a = 2 * math.pi * hand
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx+(r-50)*math.sin(a):.1f}" y2="{cy-(r-50)*math.cos(a):.1f}" stroke="{BLK}" stroke-width="14" stroke-linecap="round"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="16" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'


def cup(cx, cy, t, s=1.0):
    """Mug with moving steam, ~200px."""
    g = (f'<path d="M{cx+70} {cy-30} Q{cx+140} {cy-30} {cx+140} {cy+20} Q{cx+140} {cy+70} {cx+62} {cy+62}" fill="none" stroke="{BLK}" stroke-width="18" stroke-linecap="round"/>'
         f'<path d="M{cx-90} {cy-70} L{cx+90} {cy-70} L{cx+72} {cy+90} Q{cx} {cy+112} {cx-72} {cy+90} Z" fill="{WHT}" stroke="{BLK}" stroke-width="9" stroke-linejoin="round"/>'
         f'<ellipse cx="{cx}" cy="{cy-70}" rx="90" ry="20" fill="#7A4A21" stroke="{BLK}" stroke-width="9"/>')
    for k in (-1, 0, 1):
        w = 14 * math.sin(t * 4 + k)
        g += f'<path d="M{cx+k*46} {cy-105} q{w:.1f} -28 0 -56 q{-w:.1f} -28 0 -56" fill="none" stroke="{BLK}" stroke-width="8" stroke-linecap="round" opacity="0.55"/>'
    return grp(cx, cy, s, g)


def phone(cx, cy, t, ringing=True):
    sh = 7 * math.sin(t * 38) if ringing else 0
    g = (f'<path d="M{cx-120} {cy+90} L{cx-90} {cy-10} L{cx+90} {cy-10} L{cx+120} {cy+90} Z" fill="{BLK}"/>'
         f'<circle cx="{cx}" cy="{cy+42}" r="34" fill="{WHT}"/><circle cx="{cx}" cy="{cy+42}" r="12" fill="{BLK}"/>'
         f'<g transform="rotate({sh:.1f} {cx} {cy-50})"><path d="M{cx-150} {cy-22} Q{cx-150} {cy-96} {cx} {cy-96} Q{cx+150} {cy-96} {cx+150} {cy-22} L{cx+92} {cy-22} Q{cx+92} {cy-52} {cx} {cy-52} Q{cx-92} {cy-52} {cx-92} {cy-22} Z" fill="{PNK}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/></g>')
    if ringing:
        for k, sgn in enumerate((-1, 1)):
            for j in range(2):
                ph = (t * 2 + j * 0.5) % 1
                r0 = 30 + 50 * ph
                x = cx + sgn * 170
                g += f'<path d="M{x} {cy-70-r0:.0f} Q{x+sgn*r0*0.7:.0f} {cy-70} {x} {cy-70+r0:.0f}" fill="none" stroke="{BLK}" stroke-width="8" stroke-linecap="round" opacity="{1-ph:.2f}"/>'
    return g


def seg(x, y, w, col, h=110, lab="", fg=WHT, size=44):
    if w <= 1:
        return ""
    return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="10" fill="{col}" stroke="{BLK}" stroke-width="6"/>' + (txt(x + w / 2, y + h / 2 + size * 0.36, lab, size, fg) if lab and w > size * len(lab) * 0.9 else "")


def d0(t, T):
    out = head(t, "6時間をこえて働くと", 84, "休憩は45分以上", 112)
    tf = 0.2 * T
    p = clamp((t - tf) / (0.3 * T))
    out += grp(300, 770, pop(t, 0.1), clock(300, 770, 190, 0.52 * p, 0.52 * p))
    tb = 0.55 * T
    out += grp(300, 770, pop(t, tf + 0.3, 0.3), txt(396, 740, "6時間超", 44, WHT if p > 0.4 else BLK))
    out += grp(740, 640, pop(t, tb), pill(740, 640, "休憩", 60, 260, PNK))
    out += grp(740, 830, pop(t, tb + 0.25) * (1 + 0.03 * math.sin(t * 8)), txt(740, 890, "45分", 180, PNK))
    return out


def d1(t, T):
    out = head(t, "8時間をこえたら", 88, "休憩は1時間以上", 104)
    rows = [("6時間をこえる日", 45, "45分以上", BLU, 0.08 * T), ("8時間をこえる日", 60, "1時間以上", PNK, 0.45 * T)]
    for k, (lab, v, val, col, t0) in enumerate(rows):
        y = 570 + k * 215
        out += grp(330, y + 20, pop(t, t0, 0.3), txt(120, y + 40, lab, 56, BLK, "start"))
        w = v * 8.2
        out += hbar(120, y + 66, w * prog(t, t0 + 0.15, 0.7), col, 90)
        out += grp(120 + w + 150, y + 111, pop(t, t0 + 0.7, 0.3), txt(120 + w + 26, y + 133, val, 62, BLK, "start"))
    return out


def d2(t, T):
    out = head(t, "残業で8時間をこえたら", 78, "休憩を追加", 124)
    y = 660
    out += seg(120, y, 290 * prog(t, 0.15, 0.4), BLU, lab="仕事")
    out += seg(410, y, 80 * prog(t, 0.5, 0.25), PNK)
    out += seg(490, y, 290 * prog(t, 0.7, 0.4), BLU, lab="仕事")
    out += grp(450, y - 45, pop(t, 0.6, 0.3), txt(450, y - 30, "45分", 46, PNK))
    out += f'<line x1="790" y1="{y-90}" x2="790" y2="{y+150}" stroke="{BLK}" stroke-width="10" stroke-dasharray="18 12"/>' + grp(790, y - 120, pop(t, 0.3), txt(790, y - 104, "8時間", 46))
    tz = 0.4 * T
    out += seg(800, y, 160 * prog(t, tz, 0.6), RED, lab="残業", size=42)
    ta = tz + 0.8
    out += grp(880, y + 180, pop(t, ta) * (1 + 0.05 * math.sin(t * 8)), pill(880, y + 180, "＋15分", 46, 220, PNK))
    out += grp(420, 950, pop(t, ta + 0.4), txt(420, 968, "45分＋15分＝1時間", 60))
    return out


def d3(t, T):
    out = head(t, "休憩は", 88, "仕事のとちゅうに", 108)
    y = 650
    out += f'<rect x="120" y="{y}" width="840" height="120" rx="12" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
    out += grp(160, y + 180, pop(t, 0.15, 0.3), txt(120, y + 190, "始業", 46, BLK, "start")) + grp(920, y + 180, pop(t, 0.15, 0.3), txt(960, y + 190, "終業", 46, BLK, "end"))
    tm = 0.45 * T
    p = prog(t, tm, 0.8)
    x = 810 - 340 * p
    out += f'<rect x="{x:.1f}" y="{y-14}" width="150" height="148" rx="12" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(x + 75, y + 78, "休憩", 54, WHT)
    bad = (f'<circle cx="885" cy="{y-80}" r="44" fill="{BLK}"/>' + txt(885, y - 58, "×", 62, WHT))
    out += grp(885, y - 80, pop(t, 0.12 * T, 0.3), bad, op=1 - p)
    ok = (f'<circle cx="545" cy="{y-80}" r="44" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>' + txt(545, y - 58, "○", 62, WHT))
    out += grp(545, y - 80, pop(t, tm + 0.8, 0.3), ok)
    out += grp(540, 945, pop(t, tm + 1.0), pill(540, 945, "終わりにまとめるのは×", 50, 640))
    return out


def d4(t, T):
    out = head(t, "昼休みの電話番は", 88, "休憩じゃない", 124)
    ts = 0.4 * T
    out += grp(300, 740, pop(t, 0.15), phone(300, 740, t, True))
    out += grp(300, 925, pop(t, 0.3), pill(300, 925, "電話番・来客当番", 42, 400))
    st = (f'<rect x="545" y="610" width="410" height="150" rx="18" fill="{WHT}" stroke="{PNK}" stroke-width="12"/>' + txt(750, 712, "仕事の時間", 72, PNK))
    out += grp(750, 685, pop(t, ts, 0.3) * (1 + 0.6 * (1 - prog(t, ts, 0.3))), st, rot=-6)
    out += grp(750, 870, pop(t, 0.7 * T), cup(750, 880, t, 0.5))
    out += grp(750, 960, pop(t, 0.7 * T + 0.2), txt(750, 985, "休憩は別に必要", 50))
    return out


def d5(t, T):
    out = head(t, "休憩は", 88, "法律で守られてる", 108)
    out += cup(330, 730 - 12 * abs(math.sin(t * 5)), t, 0.85 * pop(t, 0.2))
    out += grp(720, 700, pop(t, 0.35), clock(720, 700, 120, 0.125, (t * 0.25) % 1))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["6時間をこえて働く日は、45分以上の休憩が、法律で決まっています。"], cap="6時間超なら45分以上", note="※労働基準法 第34条", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.2", "swish"), ("f0.55", "pop"), ("f0.55+0.25", "ding")]),
    dict(narr=["8時間をこえる日は、1時間以上です。"], cap="8時間超なら1時間以上", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.45", "tick"), ("f0.45+0.7", "ding")]),
    dict(narr=["休憩45分の人が、残業で8時間をこえたら、追加の休憩が必要です。"], cap="合計1時間になるよう追加", csize=60, draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "tick"), (0.5, "tick"), ("f0.4", "swish"), ("f0.4+0.8", "pop"), ("f0.4+1.2", "ding")]),
    dict(narr=["休憩は、仕事のとちゅうにとるのがルール。", "終わりにまとめては、とれません。"], cap="休憩は労働時間の途中に", csize=60, draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.45", "swish"), ("f0.45+0.8", "ding")]),
    dict(narr=["昼休みの電話番は、休憩ではなく、仕事の時間。", "会社は、別に休憩を与える必要があります。"], cap="電話番は仕事の時間", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "tick"), (0.45, "tick"), ("f0.4", "pop"), ("f0.7", "ding")]),
    dict(narr=["休憩は、法律で守られています。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v092_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v092_kyukei.mp4")
