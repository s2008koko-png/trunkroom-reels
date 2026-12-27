"""#140 国民年金保険料の産前産後期間の免除（第1号被保険者）
日本年金機構「国民年金保険料の産前産後期間の免除制度」（更新日 2026年10月1日）:
・出産予定日または出産日が属する月の前月から4か月間（産前産後期間）の国民年金保険料が免除される。
・多胎妊娠の場合は、出産予定日または出産日が属する月の3か月前から6か月間。
・対象：国民年金第1号被保険者で出産日が2019年2月1日以降の人（任意加入期間は対象外）。
・出産＝妊娠85日（4か月）以上の出産（死産・流産・早産を含む）。
・免除された期間も、保険料を納付したものとして老齢基礎年金の受給額に反映される。
・届出：出産予定日の6か月前から。出産後も届出できる。住民登録のある市（区）役所・町村役場の国民年金担当窓口へ（郵送・電子申請も可）。
・令和8年度（令和8年4月〜令和9年3月）の国民年金保険料は月額17,920円 → 4か月分 71,680円（年度をまたぐ場合は金額が変わる）。
・会社員（厚生年金）は別の制度（産前産後休業期間の厚生年金保険料等の免除）→ #089。
Sources (fetched 2026-12-27 JST):
日本年金機構 国民年金保険料の産前産後期間の免除制度 https://www.nenkin.go.jp/service/kokunen/menjo/20180810.html
日本年金機構 産前産後期間の国民年金保険料はどうなるのでしょうか。 https://www.nenkin.go.jp/section/faq/kokunen/seido/hokenryo/menjo/sanzensango.html
日本年金機構 国民年金の保険料はいくらですか。 https://www.nenkin.go.jp/section/faq/kokunen/seido/hokenryo/seidosetsumei/20150331.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#D8D8D8"
SKIN = "#FFD9B0"


def baby(cx, cy, s=1.0):
    g = (f'<circle cx="{cx}" cy="{cy}" r="62" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-6} {cy-62} Q{cx+26} {cy-96} {cx+18} {cy-58}" fill="none" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
         f'<circle cx="{cx-22}" cy="{cy-6}" r="7" fill="{BLK}"/><circle cx="{cx+22}" cy="{cy-6}" r="7" fill="{BLK}"/>'
         f'<circle cx="{cx-38}" cy="{cy+14}" r="10" fill="{PNK}" opacity="0.5"/><circle cx="{cx+38}" cy="{cy+14}" r="10" fill="{PNK}" opacity="0.5"/>'
         f'<path d="M{cx-16} {cy+20} Q{cx} {cy+38} {cx+16} {cy+20}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def person(cx, cy, col):
    return (f'<path d="M{cx-64} {cy+110} L{cx-64} {cy+36} Q{cx-64} {cy-10} {cx} {cy-10} Q{cx+64} {cy-10} {cx+64} {cy+36} L{cx+64} {cy+110} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy-56}" r="44" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
            f'<circle cx="{cx-15}" cy="{cy-60}" r="6" fill="{BLK}"/><circle cx="{cx+15}" cy="{cy-60}" r="6" fill="{BLK}"/>')


def maru(cx, cy, r=46, sw=16):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="{sw}"/>'


def office(x, y):
    g = f'<rect x="{x}" y="{y+70}" width="260" height="170" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<polygon points="{x-16},{y+74} {x+130},{y} {x+276},{y+74}" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    for k in range(4):
        g += f'<rect x="{x+26+k*58}" y="{y+100}" width="30" height="140" fill="{GRY}" stroke="{BLK}" stroke-width="5"/>'
    return g


def d0(t, T):
    out = head(t, "出産する人の国民年金", 80, "4か月分 0円", 130)
    t2 = 0.42 * T
    for k in range(4):
        x = 105 + k * 222
        tk = t2 + k * 0.09 * T
        on = t > tk
        g = f'<rect x="{x}" y="560" width="200" height="240" rx="20" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(x + 100, 614, f"{k+1}か月目", 38, WHT if on else BLK)
        if on:
            g += txt(x + 100, 750, "0円", 78, WHT)
        else:
            g += coin(x + 100, 715 + 5 * math.sin(t * 6 + k), 54)
        out += grp(x + 100, 680, pop(t, 0.1 + k * 0.08, 0.3) * (1 + 0.14 * max(0, 1 - abs(t - tk - 0.06) / 0.1)), g)
        if on:
            q = prog(t, tk, 0.5)
            if q < 1:
                out += grp(x + 100, 715 - 150 * q, 1 - q, coin(x + 100, 715 - 150 * q, 54), op=1 - q)
    p = prog(t, t2, 0.36 * T)
    val = int(round(71680 * (1 - p)))
    out += grp(540, 915, pop(t, 0.3), txt(540, 960, f"{val:,}円", 130, PNK if p >= 1 else BLK))
    return out


def d1(t, T):
    out = head(t, "対象は国民年金を", 80, "自分で納めている人", 96)
    t1, t2 = 0.1 * T, 0.6 * T
    a = person(250, 730, PNK) + txt(310, 628, "自分で納める人", 44, BLK)
    cx = 380 + 40 * math.sin(t * 4)
    a += coin(cx, 760, 40)
    out += grp(310, 720, pop(t, t1), card(110, 565, 400, 300, a))
    out += grp(450, 620, pop(t, t1 + 0.5), "")
    out += grp(310, 930, pop(t, t1 + 0.5), pill(310, 930, "対象", 50, 240, GRN))
    b = person(770, 730, GRY) + txt(770, 628, "会社員", 44, BLK)
    out += grp(770, 720, pop(t, t2), card(570, 565, 400, 300, b), op=0.95)
    out += grp(770, 930, pop(t, t2 + 0.3), pill(770, 930, "べつの免除がある", 42, 400))
    return out


def d2(t, T):
    out = head(t, "出産予定日の月の", 80, "前の月から4か月", 110)
    t1, t2 = 0.25 * T, 0.6 * T
    for k in range(6):  # months -3 .. +2 relative to the birth month (k == 3)
        x = 99 + k * 148
        single = k >= 2 and t > t1 + (k - 2) * 0.07 * T
        multi = k < 2 and t > t2 + (1 - k) * 0.06 * T
        col = PNK if single else (GRN if multi else WHT)
        g = f'<rect x="{x}" y="610" width="134" height="150" rx="14" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
        if k == 3:
            g += txt(x + 67, 742, "出産", 38, WHT if single else BLK)
        out += grp(x + 67, 685, pop(t, 0.1 + k * 0.05, 0.25), g)
    out += baby(99 + 3 * 148 + 67, 660 + 5 * math.sin(t * 5), 0.62 * pop(t, 0.4))
    q = prog(t, t1 + 0.28 * T, 0.4)
    if q > 0:
        out += f'<path d="M399 778 L399 800 L{399 + 584 * q:.1f} 800 L{399 + 584 * q:.1f} 778" fill="none" stroke="{BLK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    out += grp(690, 865, pop(t, t1 + 0.28 * T + 0.2), pill(690, 865, "4か月", 54, 260, PNK))
    out += grp(300, 560, pop(t, t2 + 0.3), pill(300, 560, "ふたご以上は3か月前から", 36, 480, GRN))
    out += grp(690, 960, pop(t, t2 + 0.5), pill(690, 960, "ふたご以上は6か月", 42, 440, GRN))
    return out


def d3(t, T):
    out = head(t, "免除のあいだも", 80, "年金額に反映される", 96)
    out += grp(250, 700, pop(t, 0.15), card(110, 570, 290, 250, icon("wallet", 190, 590) + txt(255, 790, "払うのは0円", 40, PNK)))
    # pension tank filling
    tx, ty, tw, th = 640, 560, 280, 330
    g = f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="20" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(4):
        tk = 0.3 * T + k * 0.1 * T
        p = prog(t, tk, 0.35)
        if p > 0:
            yy = ty + th - 14 - (k + 1) * 74
            g += grp(tx + tw / 2, yy + 34, p, f'<rect x="{tx+16}" y="{yy}" width="{tw-32}" height="66" rx="10" fill="{GRN}" stroke="{BLK}" stroke-width="5"/>' + txt(tx + tw / 2, yy + 46, f"{k+1}か月", 38, WHT))
    out += grp(tx + tw / 2, ty + th / 2, pop(t, 0.25), g)
    out += grp(780, 930, pop(t, 0.3), txt(780, 945, "年金の記録", 44, BLK))
    for k in range(3):
        ph = (t * 1.2 + k / 3) % 1
        out += f'<circle cx="{430 + 180 * ph:.1f}" cy="700" r="12" fill="{BLK}" opacity="{0.9 - 0.6 * ph:.2f}"/>'
    out += grp(330, 930, pop(t, 0.72 * T), pill(330, 930, "納めた扱い", 46, 330, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし自動ではない", 80, "届け出が必要", 120)
    out += grp(800, 700, pop(t, 0.2), office(670, 580))
    out += grp(800, 870, pop(t, 0.3), txt(800, 880, "市区町村の窓口など", 38, BLK))
    p = prog(t, 0.25 * T, 0.9)
    fx, fy = 220 + 330 * p, 700 - 80 * math.sin(p * math.pi)
    f = (f'<rect x="{fx-80:.1f}" y="{fy-105:.1f}" width="160" height="210" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         + txt(fx, fy - 46, "届出書", 40, BLK)
         + f'<line x1="{fx-50:.1f}" y1="{fy:.1f}" x2="{fx+50:.1f}" y2="{fy:.1f}" stroke="{BLK}" stroke-width="6"/><line x1="{fx-50:.1f}" y1="{fy+36:.1f}" x2="{fx+50:.1f}" y2="{fy+36:.1f}" stroke="{BLK}" stroke-width="6"/>'
         f'<line x1="{fx-50:.1f}" y1="{fy+72:.1f}" x2="{fx+10:.1f}" y2="{fy+72:.1f}" stroke="{PNK}" stroke-width="8"/>')
    out += grp(fx, fy, pop(t, 0.15), f, rot=-6 + 6 * p)
    t2 = 0.55 * T
    out += grp(330, 955, pop(t, t2), pill(330, 955, "予定日の6か月前から", 40, 470, PNK))
    out += grp(790, 955, pop(t, t2 + 0.35), pill(790, 955, "出産後もOK", 40, 320, GRN))
    return out


def d5(t, T):
    out = head(t, "出産が決まったら", 80, "届け出を忘れずに", 104)
    out += baby(540, 690 - 16 * abs(math.sin(t * 5)), 1.25 * pop(t, 0.2))
    for k, cx in enumerate((250, 830)):
        out += grp(cx, 700, pop(t, 0.35 + k * 0.15), coin(cx, 700 + 8 * math.sin(t * 6 + k * 2), 56))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["出産する人は、国民年金の保険料が、4か月分、0円に。"], cap="4か月分の保険料が0円", note="※令和8年度 月17,920円×4か月の場合", draw=d0,
         sfx=[(0.0, "whoosh")] + [(f"f{0.42 + k * 0.09:.2f}", "tick") for k in range(4)] + [("f0.42", "drop"), ("f0.78", "ding")]),
    dict(narr=["対象は、国民年金を自分で納めている人。", "会社員は、べつの免除です。"], cap="自分で納めている人", note="※国民年金の第1号被保険者", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.1+0.5", "ding"), ("f0.6", "pop")]),
    dict(narr=["期間は、出産予定日の、前の月から4か月。", "ふたご以上なら、6か月です。"], cap="前の月から4か月間", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.25", "tick"), ("f0.32", "tick"), ("f0.39", "tick"), ("f0.46", "tick"), ("f0.53+0.2", "ding"), ("f0.6", "pop"), ("f0.66", "pop")]),
    dict(narr=["しかも、納めたものとして、年金額に反映されます。"], cap="納めたものとして反映", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "tick"), ("f0.4", "tick"), ("f0.5", "tick"), ("f0.6", "tick"), ("f0.72", "ding")]),
    dict(narr=["ただし、届け出が必要。", "予定日の6か月前から、市区町村の窓口などに出せます。"], cap="予定日の6か月前から", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.25", "swish"), ("f0.55", "pop"), ("f0.55+0.35", "ding")]),
    dict(narr=["出産が決まったら、届け出を忘れずに。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v140_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v140_sanzensangomenjo.mp4")
