"""#146 配当金の税金（上場株式の配当）
国税庁 タックスアンサー No.1330 配当金を受け取ったとき（配当所得）（令和8年4月1日現在法令等）:
・上場株式等の配当等（大口株主等を除く）は、支払いのとき 所得税及び復興特別所得税15.315%＋地方税5%が源泉徴収される（合計20.315%）。
  （令和9年1月1日以後は復興特別所得税率が1.1%になり、防衛特別所得税〈所得税額の1%〉が加わる）
・配当所得は原則 総合課税。上場株式等の配当等（大口株主等を除く）は申告分離課税も選べる。
・上場株式等の配当等（大口株主等を除く）は、金額にかかわらず確定申告不要制度を選べる。
  申告不要を選んだ配当の源泉徴収税額は、税額から控除できない。
・総合課税を選んだ配当所得は、配当控除の対象（一部を除く）。
Sources (fetched 2026-12-29 JST):
国税庁 No.1330 配当金を受け取ったとき(配当所得) https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1330.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#D8D8D8"
NOTE = "※上場株式の配当・大口株主を除く"


def check(cx, cy, p, r=30):
    if p <= 0:
        return ""
    a = clamp(p / 0.4)
    b = clamp((p - 0.4) / 0.6)
    d = f'M{cx-r} {cy} L{cx-r+r*0.7*a:.1f} {cy+r*0.7*a:.1f}'
    if b > 0:
        d += f' L{cx-r*0.3+r*1.4*b:.1f} {cy+r*0.7-r*1.5*b:.1f}'
    return f'<path d="{d}" fill="none" stroke="{GRN}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'


def d0(t, T):
    out = head(t, "配当金100円もらうと", 80, "約20円は税金", 124)
    t1 = 0.45 * T
    p = prog(t, t1, 0.8)
    out += monster(850, 640, RED, t, 0.55 * pop(t, 0.15), chomp=t > t1)
    out += monster(850, 870, BLU, t + 0.4, 0.55 * pop(t, 0.25), chomp=t > t1)
    for k in range(10):
        r, c = divmod(k, 5)
        x, y = 150 + c * 100, 625 + r * 110
        s = pop(t, 0.05 + k * 0.04, 0.25)
        if c == 4:
            tx, ty = 850, (650 if r == 0 else 880)
            x, y = x + (tx - x) * p, y + (ty - y) * p - 70 * math.sin(math.pi * p)
            s *= 1 - clamp((p - 0.85) / 0.15)
        out += grp(x, y, s, coin(x, y, 44))
    val = int(round(100 - 20 * p))
    out += grp(350, 900, pop(t, 0.3), txt(350, 945, ("約" if p >= 1 else "") + f"{val}円", 130, PNK if p >= 1 else BLK))
    return out


def d1(t, T):
    out = head(t, "引かれるのは合計", 80, "20.315%", 150, tb=0.6 * T)
    rows = [("所得税など", 15.315, RED, "15.315%", 0.1 * T), ("住民税", 5, BLU, "5%", 0.5 * T)]
    for k, (lab, v, col, val, t0) in enumerate(rows):
        y = 550 + k * 165
        out += grp(250, y + 20, pop(t, t0, 0.3), txt(130, y + 40, lab, 48, BLK, "start"))
        out += hbar(130, y + 58, v * 28 * prog(t, t0 + 0.15, 0.6), col, 70)
        out += grp(130 + v * 28 + 110, y + 93, pop(t, t0 + 0.6, 0.3), txt(130 + v * 28 + 20, y + 113, val, 56, BLK, "start"))
        out += monster(905, y + 85 - 8 * abs(math.sin(t * 5 + k)), col, t + k * 0.3, 0.42 * pop(t, t0 + 0.1))
    out += grp(540, 935, pop(t, 0.6 * T + 0.5) * (1 + 0.03 * math.sin(t * 8)), pill(540, 935, "合計 20.315%", 56, 560, PNK))
    return out


def d2(t, T):
    out = head(t, "先に引かれているから", 80, "申告しなくてもOK", 100)
    sheet = f'<rect x="150" y="560" width="340" height="420" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(320, 635, "確定申告書", 46, BLK)
    for k in range(4):
        sheet += f'<line x1="190" y1="{700+k*65}" x2="{450 if k < 3 else 340}" y2="{700+k*65}" stroke="{GRY}" stroke-width="14" stroke-linecap="round"/>'
    out += grp(320, 770, pop(t, 0.1), sheet)
    t1 = 0.5 * T
    st = f'<circle cx="320" cy="800" r="112" fill="{WHT}" fill-opacity="0.85" stroke="{PNK}" stroke-width="14"/>' + txt(320, 832, "不要", 92, PNK)
    s = pop(t, t1, 0.3)
    out += grp(320, 800, s * (1 + 0.6 * (1 - clamp((t - t1) / 0.3))) if s > 0 else 0, st, rot=-14)
    inner = txt(770, 680, "配当の税金", 46, BLK) + txt(770, 770, "20.315%", 68, PNK) + txt(735, 880, "天引きずみ", 44, BLK)
    out += grp(770, 760, pop(t, 0.15 * T), card(580, 610, 380, 320, inner))
    out += check(900, 862, prog(t, 0.15 * T + 0.5, 0.4), 26)
    return out


def d3(t, T):
    out = head(t, "でも申告もえらべる", 88, "方法は2つ", 140)
    rows = (("1", "総合課税", "給料などと合わせて計算", RED, 0.05 * T, -1), ("2", "申告分離課税", "ほかの所得と分けて計算", BLU, 0.42 * T, 1))
    for k, (n, lab, sub, col, t0, side) in enumerate(rows):
        y = 545 + k * 230
        p = prog(t, t0, 0.5)
        dx = side * 900 * (1 - p)
        dot = f'<circle cx="{200+dx:.1f}" cy="{y+100}" r="{46 + 4 * math.sin(t * 6 + k):.1f}" fill="{col}" stroke="{BLK}" stroke-width="7"/>' + txt(200 + dx, y + 122, n, 60, WHT)
        if t >= t0:
            out += card(110 + dx, y, 860, 200, dot + txt(280 + dx, y + 92, lab, 66, BLK, "start") + txt(280 + dx, y + 158, sub, 38, PNK, "start"))
    out += grp(815, 610, pop(t, 0.05 * T + 0.6), pill(815, 610, "配当控除あり", 36, 270, GRN))
    return out


def d4(t, T):
    out = head(t, "ただし申告しないと", 80, "引かれた分はそのまま", 88)
    a = 13 * math.sin(t * 1.9) * (1 - 0.6 * prog(t, 0.6 * T, 1.0))
    ra = math.radians(a)
    out += f'<line x1="540" y1="630" x2="540" y2="905" stroke="{BLK}" stroke-width="18" stroke-linecap="round"/><rect x="420" y="895" width="240" height="30" rx="10" fill="{BLK}"/>'
    L = 290
    ends = []
    for sgn in (-1, 1):
        ends.append((540 + sgn * L * math.cos(ra), 630 + sgn * L * math.sin(ra)))
    out += f'<line x1="{ends[0][0]:.1f}" y1="{ends[0][1]:.1f}" x2="{ends[1][0]:.1f}" y2="{ends[1][1]:.1f}" stroke="{BLK}" stroke-width="16" stroke-linecap="round"/><circle cx="540" cy="630" r="22" fill="{PNK}" stroke="{BLK}" stroke-width="7"/>'
    for (ex, ey), lab, col in zip(ends, ("申告する", "しない"), (BLU, RED)):
        py = ey + 150
        g = (f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{ex-90:.1f}" y2="{py:.1f}" stroke="{BLK}" stroke-width="6"/><line x1="{ex:.1f}" y1="{ey:.1f}" x2="{ex+90:.1f}" y2="{py:.1f}" stroke="{BLK}" stroke-width="6"/>'
             f'<path d="M{ex-110:.1f} {py:.1f} Q{ex:.1f} {py+70:.1f} {ex+110:.1f} {py:.1f} Z" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
             + pill(ex, py - 42, lab, 40, 230, col))
        out += grp(ex, py, pop(t, 0.15), g)
    out += grp(540, 968, pop(t, 0.5 * T) * (1 + 0.03 * math.sin(t * 8)), pill(540, 968, "えらぶのは自分", 42, 400, PNK))
    return out


def d5(t, T):
    out = head(t, "配当の税金は", 80, "3つからえらべる", 110)
    for k, (lab, col) in enumerate((("申告不要", BLK), ("総合課税", RED), ("申告分離課税", BLU))):
        cx = 540 + (k - 1) * 0 + 40 * math.sin(t * 3 + k * 2.1)
        y = 580 + k * 96
        out += grp(540, y, pop(t, 0.15 + k * 0.15), pill(cx, y, lab, 46, 420, col))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["株の配当金、100円もらっても、約20円は、先に税金で引かれます。"], cap="手元には約80円", note="※上場株式の配当・税率20.315%", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "swish"), ("f0.45+0.6", "chomp"), ("f0.45+0.9", "ding")]),
    dict(narr=["所得税などが15.315パーセント、住民税が5パーセント。"], cap="所得税など＋住民税", note=NOTE, draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.5", "tick"), ("f0.6+0.5", "ding")]),
    dict(narr=["先に引かれているので、確定申告をしないで、終わりにできます。"], cap="確定申告は不要にできる", note=NOTE, draw=d2,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.15", "pop"), ("f0.5", "drop"), ("f0.5+0.3", "ding")]),
    dict(narr=["申告するなら、方法は2つ。", "総合課税か、申告分離課税。"], cap="総合課税か申告分離課税", note=NOTE, draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.05", "swish"), ("f0.42", "swish"), ("f0.05+0.6", "pop")]),
    dict(narr=["申告しない場合、引かれた税金は、そのまま。", "どれにするかは、自分で選べます。"], cap="どれにするかは自分で", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.5", "ding")]),
    dict(narr=["配当の税金は、3つの方法から選べる。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), (0.45, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v146_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v146_haitozei.mp4")
