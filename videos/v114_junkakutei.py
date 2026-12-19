"""#114 準確定申告（亡くなった人の確定申告・相続人が4か月以内に）
年の中途で死亡した人：相続人等（包括受遺者を含む）が、1月1日から死亡した日までに確定した所得金額・税額を計算して申告と納税。
期限：相続の開始があったことを知った日の翌日から4か月以内。提出先：被相続人の死亡当時の納税地の税務署長。
相続人が2人以上：各相続人等が連署で提出（他の相続人等の氏名を付記して別々に提出することもできる）。
医療費控除：死亡の日までに被相続人が支払った医療費が対象。死亡後に相続人等が支払った分は含められない。
Sources (fetched 2026-12-19; 令和8年4月1日現在法令等):
国税庁 No.2022 納税者が死亡したときの確定申告（準確定申告）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2022.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#C9CDD2"
SKIN = "#FFD9B0"


def sheet(cx, cy, title, s=1.0, rot=0.0, col=PNK):
    g = (f'<rect x="{cx-115}" y="{cy-145}" width="230" height="290" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-97}" y="{cy-123}" width="194" height="52" rx="8" fill="{col}"/>' + txt(cx, cy - 85, title, 34, WHT))
    for k in range(4):
        g += f'<line x1="{cx-84}" y1="{cy-34+k*44}" x2="{cx+84-(56 if k == 3 else 0)}" y2="{cy-34+k*44}" stroke="{BLK}" stroke-width="8" opacity="0.35" stroke-linecap="round"/>'
    return grp(cx, cy, s, g, rot=rot)


def person(cx, cy, col, s=1.0, op=1.0, face=True):
    g = (f'<path d="M{cx-64} {cy+95} Q{cx-64} {cy-12} {cx} {cy-16} Q{cx+64} {cy-12} {cx+64} {cy+95} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-62}" r="42" fill="{SKIN if face else GRY}" stroke="{BLK}" stroke-width="7"/>')
    if face:
        g += (f'<circle cx="{cx-14}" cy="{cy-66}" r="5" fill="{BLK}"/><circle cx="{cx+14}" cy="{cy-66}" r="5" fill="{BLK}"/>'
              f'<path d="M{cx-12} {cy-48} Q{cx} {cy-40} {cx+12} {cy-48}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    return grp(cx, cy, s, g, op=op)


def office(cx, cy, s=1.0):
    g = (f'<polygon points="{cx-120},{cy-50} {cx},{cy-120} {cx+120},{cy-50}" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-105}" y="{cy-50}" width="210" height="150" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    for dx in (-70, -24, 22, 68):
        g += f'<rect x="{cx+dx-9}" y="{cy-30}" width="18" height="110" fill="{BLK}" opacity="0.8"/>'
    g += f'<rect x="{cx-125}" y="{cy+92}" width="250" height="24" rx="6" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def timeline(t, t0, frac, y=700, h=80):
    """Year bar Jan..Dec, gold fill grows to frac. Returns (svg, x of the marker, progress)."""
    x, w = 130, 820
    p = prog(t, t0, 1.0)
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{GRY}" stroke="{BLK}" stroke-width="8"/>'
    out += f'<rect x="{x+4}" y="{y+4}" width="{max(0, w*frac*p-8):.1f}" height="{h-8}" rx="10" fill="{GLD}"/>'
    for k in range(1, 12):
        out += f'<line x1="{x+w/12*k:.1f}" y1="{y+4}" x2="{x+w/12*k:.1f}" y2="{y+h-4}" stroke="{BLK}" stroke-width="3" opacity="0.35"/>'
    mx = x + w * frac * p
    out += f'<line x1="{mx:.1f}" y1="{y-26}" x2="{mx:.1f}" y2="{y+h+26}" stroke="{PNK}" stroke-width="12" stroke-linecap="round"/>'
    return out, mx, p


def d0(t, T):
    out = head(t, "亡くなった人の確定申告", 80, "4か月以内", 136)
    out += sheet(240, 770, "確定申告", 0.95 * pop(t, 0.15), rot=3 * math.sin(t * 3))
    cx, cy, r = 700, 760, 165
    out += grp(cx, cy, pop(t, 0.2), f'<circle cx="{cx}" cy="{cy}" r="{r+10}" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    t0 = 0.4 * T
    for k in range(4):
        tk = t0 + k * 0.28
        if t < tk:
            continue
        a0, a1 = math.radians(-90 + k * 90 + 3), math.radians(-90 + (k + 1) * 90 - 3)
        s = 1 + 0.12 * (1 - clamp((t - tk) / 0.25))
        w = (f'<path d="M{cx} {cy} L{cx+r*math.cos(a0):.1f} {cy+r*math.sin(a0):.1f} A{r} {r} 0 0 1 {cx+r*math.cos(a1):.1f} {cy+r*math.sin(a1):.1f} Z" '
             f'fill="{GLD if k < 3 else PNK}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>')
        am = (a0 + a1) / 2
        w += txt(cx + 95 * math.cos(am), cy + 95 * math.sin(am) + 22, f"{k+1}", 62, BLK if k < 3 else WHT)
        out += grp(cx, cy, s, w)
    out += grp(700, 975, pop(t, t0 + 1.2), txt(700, 990, "か月", 48, BLK))
    return out


def d1(t, T):
    out = head(t, "この手続きの名前は", 90, "準確定申告", 140)
    out += person(200, 760, GRY, 1.0 * pop(t, 0.15), op=0.6, face=False)
    out += grp(200, 920, pop(t, 0.3), pill(200, 920, "亡くなった人", 34, 250, GRY, BLK))
    t0 = 0.45 * T
    p = prog(t, t0, 0.8)
    for k, (cx, col) in enumerate(((720, BLU), (880, GRN))):
        out += person(cx, 770 - 12 * abs(math.sin(t * 5 + k)) * (1 if p >= 1 else 0), col, 0.9 * pop(t, 0.3 + k * 0.15))
    out += sheet(330 + 280 * p, 740 - 80 * math.sin(math.pi * p), "準確定申告", 0.55 * pop(t, 0.25), rot=-6 * (1 - p))
    out += grp(800, 930, pop(t, t0 + 0.8) * (1 + 0.04 * math.sin(t * 8)), pill(800, 930, "相続人が申告", 46, 360, PNK))
    return out


def d2(t, T):
    out = head(t, "計算するのは", 96, "1月1日〜亡くなった日", 88)
    tl, mx, p = timeline(t, 0.25 * T, 0.62)
    out += grp(540, 740, pop(t, 0.15), tl)
    out += grp(160, 660, pop(t, 0.3), txt(130, 672, "1月1日", 44, BLK, "start"))
    out += grp(900, 850, pop(t, 0.3), txt(950, 862, "12月31日", 38, "#777", "end"))
    out += grp(mx, 620, pop(t, 0.25 * T + 1.0), pill(mx, 620, "亡くなった日", 40, 300, PNK))
    out += grp(540, 940, pop(t, 0.25 * T + 1.4) * (1 + 0.03 * math.sin(t * 8)), pill(540, 940, "ここまでの所得を計算", 46, 540, BLK, YEL))
    return out


def d3(t, T):
    out = head(t, "相続人が2人以上なら", 90, "みんなの名前で出す", 100)
    x, y = 130, 560
    form = (f'<rect x="{x}" y="{y}" width="380" height="420" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{x+24}" y="{y+24}" width="332" height="64" rx="8" fill="{PNK}"/>' + txt(x + 190, y + 72, "準確定申告", 44, WHT))
    out += grp(x + 190, y + 210, pop(t, 0.15), form)
    cols = (BLU, GRN, RED)
    for k in range(3):
        tk = 0.2 * T + k * 0.2 * T
        out += person(640 + k * 140, 760 - 14 * abs(math.sin(t * 5 + k)), cols[k], 0.8 * pop(t, tk))
        p = prog(t, tk + 0.2, 0.6)
        if p <= 0:
            continue
        yy = y + 150 + k * 95
        out += f'<circle cx="{x+60}" cy="{yy}" r="18" fill="{cols[k]}" stroke="{BLK}" stroke-width="5"/>'
        n = max(2, int(22 * p))
        pts = " ".join(f"{x+100+j*10:.0f},{yy+14*math.sin(j*1.3+k):.1f}" for j in range(n))
        out += f'<polyline points="{pts}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    out += grp(780, 930, pop(t, 0.8 * T), pill(780, 930, "相続人の名前", 40, 320))
    return out


def d4(t, T):
    out = head(t, "医療費控除に入るのは", 86, "亡くなる日までの分", 100)
    tl, mx, p = timeline(t, 0.1, 0.55, y=790, h=50)
    out += tl
    t0 = 1.0
    for k, x in enumerate((190, 340, 490, 690, 850)):
        ok = k < 3
        tk = t0 + k * 0.25
        s = pop(t, tk, 0.3)
        r = (f'<rect x="{x-50}" y="610" width="100" height="130" rx="8" fill="{WHT if ok else GRY}" stroke="{BLK}" stroke-width="7"/>'
             + txt(x, 668, "¥", 46, BLK)
             + f'<line x1="{x-28}" y1="700" x2="{x+28}" y2="700" stroke="{BLK}" stroke-width="6" opacity="0.4" stroke-linecap="round"/>')
        out += grp(x, 675, s, r)
        tm = 0.5 * T + k * 0.18
        if ok:
            out += grp(x, 675, pop(t, tm, 0.25), f'<circle cx="{x}" cy="675" r="44" fill="none" stroke="{GRN}" stroke-width="14"/>')
        else:
            out += grp(x, 675, pop(t, tm, 0.25), f'<line x1="{x-36}" y1="639" x2="{x+36}" y2="711" stroke="{RED}" stroke-width="14" stroke-linecap="round"/>'
                       f'<line x1="{x+36}" y1="639" x2="{x-36}" y2="711" stroke="{RED}" stroke-width="14" stroke-linecap="round"/>')
    out += grp(340, 930, pop(t, 0.5 * T + 0.5), pill(340, 930, "払った分は入る", 40, 360, GRN))
    out += grp(770, 930, pop(t, 0.5 * T + 0.9), pill(770, 930, "あとは入らない", 40, 360, BLK))
    out += grp(mx, 580, pop(t, 0.9), txt(mx + 20, 590, "亡くなった日", 34, PNK))
    return out


def d5(t, T):
    out = head(t, "期限は4か月", 110, "早めに税務署へ", 116)
    out += sheet(250, 700 - 14 * abs(math.sin(t * 5)), "準確定申告", 0.75 * pop(t, 0.2), rot=-4)
    out += office(810, 700, 0.8 * pop(t, 0.3))
    for k in range(3):
        a = (t * 1.2 + k / 3) % 1
        out += f'<circle cx="{400+260*a:.1f}" cy="700" r="12" fill="{BLK}" opacity="{0.9*math.sin(math.pi*a):.2f}"/>'
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["家族が亡くなったら、その人の確定申告は、4か月以内です。"], cap="期限は4か月以内", note="※申告が必要な場合。知った日の翌日から", draw=d0,
         sfx=[(0.0, "whoosh"), (0.2, "pop")] + [(f"f0.4+{k*0.28:.2f}", "tick") for k in range(4)] + [("f0.4+1.2", "ding")]),
    dict(narr=["これを、準確定申告といいます。", "申告するのは、そうぞくにんです。"], cap="申告するのは相続人", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "swish"), ("f0.45+0.8", "ding")]),
    dict(narr=["計算するのは、1月1日から、亡くなった日までのぶんです。"], cap="1月1日から亡くなった日", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.25", "drop"), ("f0.25+1.0", "pop"), ("f0.25+1.4", "pop")]),
    dict(narr=["そうぞくにんが2人以上なら、みんなの名前を書いて出します。"], cap="相続人みんなの名前で", note="※連署。別々に出す方法もある", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.2", "pop"), ("f0.4", "pop"), ("f0.6", "pop"), ("f0.8", "ding")]),
    dict(narr=["医療費控除に入るのは、亡くなる日までに払った分だけです。"], cap="あとで払った分は入らない", csize=58, draw=d4,
         sfx=[(0.0, "whoosh")] + [(1.0 + k * 0.25, "tick") for k in range(5)] + [("f0.5", "ding"), ("f0.5+0.6", "drop")]),
    dict(narr=["期限は4か月。早めに税務署へ。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v114_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v114_junkakutei.mp4")
