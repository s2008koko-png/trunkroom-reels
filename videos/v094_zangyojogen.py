"""#094 残業時間の上限 — 労働時間は原則1日8時間・1週40時間以内。これをこえて働かせるには36協定の締結と所轄労働基準監督署長への届出が必要。
時間外労働の上限は原則 月45時間・年360時間。臨時的な特別の事情があって労使が合意する場合（特別条項）でも、時間外労働は年720時間以内、
時間外労働＋休日労働は月100時間未満・2〜6か月平均80時間以内、月45時間をこえられるのは年6か月まで。違反には罰則が科されるおそれ。
Sources (fetched 2026-12-12):
厚生労働省 働き方改革特設サイト 時間外労働の上限規制
  https://hatarakikatakaikaku.mhlw.go.jp/overtime.html
厚生労働省 時間外労働の上限規制 わかりやすい解説
  https://www.mhlw.go.jp/content/001140962.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def dial(cx, cy, r, frac, limit=0.45):
    """Half-circle meter 0..100: green up to `limit`, red beyond, needle at `frac`."""
    def pt(f, rr):
        a = math.pi * (1 - f)
        return cx + rr * math.cos(a), cy - rr * math.sin(a)

    def sector(f0, f1, col):
        (x0, y0), (x1, y1) = pt(f0, r), pt(f1, r)
        return f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f} Z" fill="{col}"/>'
    g = sector(0, limit, GRN) + sector(limit, 1, RED)
    g += f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy} Z" fill="none" stroke="{BLK}" stroke-width="10" stroke-linejoin="round"/>'
    g += f'<path d="M{cx-r*0.55} {cy} A{r*0.55} {r*0.55} 0 0 1 {cx+r*0.55} {cy} Z" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    (lx0, ly0), (lx1, ly1) = pt(limit, r * 0.55), pt(limit, r + 26)
    g += f'<line x1="{lx0:.1f}" y1="{ly0:.1f}" x2="{lx1:.1f}" y2="{ly1:.1f}" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>'
    nx, ny = pt(frac, r * 0.92)
    g += f'<line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="{BLK}" stroke-width="16" stroke-linecap="round"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="24" fill="{PNK}" stroke="{BLK}" stroke-width="7"/>'


def person(cx, cy, col, lab, pw=250):
    g = (f'<path d="M{cx-80} {cy+150} Q{cx-80} {cy+40} {cx} {cy+40} Q{cx+80} {cy+40} {cx+80} {cy+150} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-10}" r="56" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-20}" cy="{cy-14}" r="7" fill="{BLK}"/><circle cx="{cx+20}" cy="{cy-14}" r="7" fill="{BLK}"/>'
         f'<path d="M{cx-18} {cy+10} Q{cx} {cy+26} {cx+18} {cy+10}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>')
    return g + pill(cx, cy + 195, lab, 40, pw)


def paper(cx, cy, t, t0):
    g = card(cx - 115, cy - 150, 230, 300)
    g += txt(cx, cy - 70, "36協定", 58, PNK)
    for k in range(3):
        w = 160 * prog(t, t0 + 0.2 + k * 0.15, 0.25)
        if w > 2:
            g += f'<rect x="{cx-80}" y="{cy-30+k*48}" width="{w:.1f}" height="20" rx="10" fill="{BLK}" opacity="0.25"/>'
    return g


def d0(t, T):
    out = head(t, "残業には上限がある", 92, "原則 月45時間", 116)
    tn = 0.3 * T
    p = prog(t, tn, 1.1)
    f = 0.45 * p + (0.012 * math.sin(t * 26) if p >= 1 else 0)
    out += grp(330, 800, pop(t, 0.1), dial(330, 930, 230, f))
    out += grp(800, 640, pop(t, tn + 1.1), pill(800, 640, "残業の上限", 48, 340, PNK))
    out += grp(810, 760, pop(t, tn + 1.3) * (1 + 0.03 * math.sin(t * 8)), txt(810, 790, "月45時間", 84, PNK))
    out += grp(810, 900, pop(t, 0.72 * T), txt(810, 925, "年360時間", 70))
    return out


def d1(t, T):
    out = head(t, "そもそも働く時間は", 88, "1日8時間まで", 124)
    rows = [("1日", 8, "8時間", BLU, 0.1 * T, 52.0), ("1週間", 40, "40時間", GRN, 0.5 * T, 14.5)]
    for k, (lab, v, val, col, t0, u) in enumerate(rows):
        y = 570 + k * 215
        out += grp(200, y + 20, pop(t, t0, 0.3), txt(120, y + 40, lab, 60, BLK, "start"))
        w = v * u
        out += hbar(120, y + 66, w * prog(t, t0 + 0.15, 0.7), col, 90)
        for j in range(1, v if v <= 8 else 5):
            xx = 120 + w / (v if v <= 8 else 5) * j
            if xx < 120 + w * prog(t, t0 + 0.15, 0.7) - 6:
                out += f'<line x1="{xx:.1f}" y1="{y+72}" x2="{xx:.1f}" y2="{y+150}" stroke="{BLK}" stroke-width="4" opacity="0.4"/>'
        out += grp(120 + w + 130, y + 111, pop(t, t0 + 0.7, 0.3), txt(120 + w + 24, y + 135, val, 68, BLK, "start"))
    return out


def d2(t, T):
    out = head(t, "残業をさせるには", 88, "36協定が必要", 124)
    out += grp(220, 720, pop(t, 0.15), person(220, 660, BLU, "会社"))
    out += grp(830, 720, pop(t, 0.35), person(830, 660, GRN, "働く人の代表", 300))
    tp = 0.3 * T
    out += grp(540, 700, pop(t, tp), paper(540, 700, t, tp), rot=-4 + 3 * math.sin(t * 3))
    td = 0.62 * T
    out += grp(540, 945, pop(t, td) * (1 + 0.03 * math.sin(t * 8)), pill(540, 945, "労働基準監督署に届け出", 48, 620, PNK))
    return out


def d3(t, T):
    out = head(t, "特別な事情があっても", 84, "月100時間未満", 116)
    base, unit = 970, 3.4
    for k, (lab, v, val, col, t0) in enumerate((("原則", 45, "45時間", GRN, 0.15), ("特別な場合", 100, "100時間未満", RED, 0.3 * T))):
        x = 150 + k * 250
        h = v * unit * prog(t, t0, 0.6)
        out += f'<rect x="{x}" y="{base-h:.1f}" width="170" height="{h:.1f}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="7"/>' if h > 2 else ""
        out += grp(x + 85, base - v * unit - 34, pop(t, t0 + 0.55, 0.3), txt(x + 85, base - v * unit - 20, val, 40))
        if h > 60:
            out += txt(x + 85, base - 20, lab, 34 if k else 44, WHT)
    out += f'<line x1="120" y1="{base+4}" x2="610" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(800, 610, pop(t, 0.3 * T + 0.3), pill(800, 610, "1か月", 44, 220))
    ty = 0.55 * T
    out += grp(800, 740, pop(t, ty) * (1 + 0.03 * math.sin(t * 8)), pill(800, 740, "年720時間以内", 46, 380, PNK))
    out += grp(800, 870, pop(t, ty + 0.5), txt(800, 868, "月45時間ごえは", 46))
    out += grp(800, 930, pop(t, ty + 0.5), txt(800, 938, "年6か月まで", 56))
    return out


def d4(t, T):
    out = head(t, "上限をこえると", 92, "会社に罰則も", 124)
    tn = 0.15 * T
    p = prog(t, tn, 0.9)
    out += grp(330, 800, pop(t, 0.1), dial(330, 930, 230, 0.45 + 0.4 * p + (0.015 * math.sin(t * 30) if p >= 1 else 0)))
    tc = 0.5 * T
    rc = f'<rect x="690" y="580" width="220" height="300" rx="22" fill="{RED}" stroke="{BLK}" stroke-width="9"/>' + txt(800, 765, "罰則", 84, WHT)
    out += grp(800, 730, pop(t, tc, 0.3) * (1 + 0.5 * (1 - prog(t, tc, 0.3))), rc, rot=8 + 3 * math.sin(t * 6))
    out += grp(800, 950, pop(t, tc + 0.5), pill(800, 950, "会社のほうに", 44, 320))
    return out


def d5(t, T):
    out = head(t, "残業の時間には", 92, "法律の上限がある", 108)
    f = 0.25 + 0.2 * abs(math.sin(t * 1.6))
    out += grp(540, 720, pop(t, 0.2), dial(540, 820, 230, f))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["残業の上限は、原則、月45時間、ねん360時間。"], cap="原則 月45時間・年360時間", csize=56, note="※一部の業種・業務は別ルール", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.3", "swish"), ("f0.3+1.1", "ding"), ("f0.72", "pop")]),
    dict(narr=["そもそも、働く時間は、1日8時間、週40時間までが原則。"], cap="1日8時間・週40時間", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.5", "tick"), ("f0.5+0.7", "ding")]),
    dict(narr=["残業には、会社と働く人の代表が結ぶ、さぶろく協定が必要です。"], cap="残業には36協定が必要", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.35, "pop"), ("f0.3", "swish"), ("f0.62", "ding")]),
    dict(narr=["特別な事情があっても、ねん720時間以内、月100時間未満まで。"], cap="特別な場合にも上限", note="※月100時間未満は休日労働をふくむ", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "tick"), ("f0.3", "tick"), ("f0.55", "pop"), ("f0.55+0.5", "pop")]),
    dict(narr=["上限をこえて働かせると、会社に罰則が科されるおそれがあります。"], cap="こえると会社に罰則も", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.15", "swish"), ("f0.5", "drop"), ("f0.5+0.5", "pop")]),
    dict(narr=["残業には、法律の上限があります。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v094_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v094_zangyojogen.mp4")
