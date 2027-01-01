"""#155 国民年金の任意加入（60歳〜65歳・480か月まで） — 日本年金機構 任意加入制度 / パンフレット（令和8年度）"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

NOTE = "※令和8年度の額で計算した目安"


def block(x, y, s=70, col=GLD, empty=False):
    if empty:
        return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="5" stroke-dasharray="12 9"/>'
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="10" fill="{col}" stroke="{BLK}" stroke-width="6"/>'


def office(x, y, col):
    g = f'<rect x="{x}" y="{y+50}" width="200" height="130" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    g += f'<rect x="{x-12}" y="{y+20}" width="224" height="36" rx="6" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(3):
        g += f'<rect x="{x+22+k*60}" y="{y+76}" width="36" height="36" fill="{BLU}" stroke="{BLK}" stroke-width="5"/>'
    return g + f'<rect x="{x+78}" y="{y+126}" width="44" height="54" fill="{BLK}"/>'


def d0(t, T):
    out = head(t, "年金の未納分", 104, "60歳からうめられる", 98)
    t1 = 0.55 * T
    gaps = (1, 2, 3)
    for k in range(40):
        r, c = divmod(k, 10)
        x, y = 136 + c * 82, 548 + r * 82
        if k in gaps:
            out += block(x, y, empty=True)
            out += grp(x + 35, y + 35, pop(t, t1 + gaps.index(k) * 0.3), block(x, y, col=PNK))
        else:
            out += grp(x + 35, y + 35, pop(t, 0.05 + k * 0.012, 0.25), block(x, y))
    return out + grp(540, 940, pop(t, 0.4), pill(540, 940, "国民年金は40年ぶん", 48, 560))


def d1(t, T):
    out = head(t, "満額をもらうには", 92, "40年ぶん必要", 124)
    out += grp(540, 585, pop(t, 0.15), pill(540, 585, "20歳から60歳まで", 46, 480))
    p = prog(t, 0.4, 0.55 * T)
    out += grp(540, 740, pop(t, 0.25), txt(540, 800, f"{int(round(480*p))}か月", 180, PNK if p >= 0.999 else BLK))
    out += f'<rect x="120" y="860" width="840" height="100" rx="20" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    if p > 0.02:
        out += f'<rect x="126" y="866" width="{828*p:.1f}" height="88" rx="14" fill="{GLD}"/>'
    for k in range(1, 4):
        out += f'<line x1="{120+210*k}" y1="866" x2="{120+210*k}" y2="954" stroke="{BLK}" stroke-width="4" opacity="0.4"/>'
    return out


def d2(t, T):
    out = head(t, "60歳から65歳まで", 88, "自分で入れる", 124)
    out += f'<line x1="140" y1="860" x2="940" y2="860" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    for k in range(6):
        x = 140 + k * 160
        out += f'<line x1="{x}" y1="838" x2="{x}" y2="882" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(150, 940, pop(t, 0.15), txt(150, 958, "60歳", 58)) + grp(930, 940, pop(t, 0.25), txt(930, 958, "65歳", 58))
    t0, dur = 0.3, max(2.0, 0.7 * T)
    w = clamp((t - t0) / dur)
    px = 140 + 800 * w
    for k in range(5):
        tk = t0 + dur * (k + 1) / 5
        out += grp(220 + k * 160, 690, pop(t, tk - 0.1), block(170 + k * 160, 640, 100, PNK) + txt(220 + k * 160, 706, "＋1年", 32, WHT))
    hop = 18 * abs(math.sin(t * 9)) if w < 1 else 0
    out += (f'<circle cx="{px:.1f}" cy="{770-hop:.1f}" r="26" fill="{BLU}" stroke="{BLK}" stroke-width="7"/>'
            f'<path d="M{px-24:.1f} {850-hop:.1f} Q{px:.1f} {770-hop:.1f} {px+24:.1f} {850-hop:.1f} Z" fill="{BLU}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')
    return out


def d3(t, T):
    out = head(t, "5年入ると年金は", 88, "年に約10.6万円ふえる", 84)
    t1, t2 = 0.1, 0.5 * T
    L = card(100, 550, 420, 440, txt(310, 622, "払う保険料", 46) + txt(310, 712, "約108万円", 70, PNK))
    out += grp(310, 770, pop(t, t1), L)
    for k in range(5):
        tk = t1 + 0.5 + k * 0.28
        f = prog(t, tk, 0.4)
        if f > 0:
            out += coin(190 + k * 60, 930 - 150 * (1 - f) - (k % 2) * 56, 34)
    R = card(560, 550, 420, 440, txt(770, 622, "ふえる年金", 46) + txt(770, 712, "年 約10.6万円", 56, GRN))
    out += grp(770, 770, pop(t, t2), R)
    g = prog(t, t2 + 0.4, 0.8)
    if g > 0:
        h = 190 * g
        out += f'<rect x="640" y="{965-h:.1f}" width="110" height="{h:.1f}" rx="8" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
        ay = 940 - h + 10 * math.sin(t * 6)
        out += f'<polygon points="850,{ay:.1f} 800,{ay+60:.1f} 830,{ay+60:.1f} 830,{965:.1f} 870,{965:.1f} 870,{ay+60:.1f} 900,{ay+60:.1f}" fill="{PNK}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
    return out


def d4(t, T):
    out = head(t, "入れない人もいる", 92, "条件をチェック", 116)
    rows = [("厚生年金に加入中の人", 0.1), ("繰上げで受給中の人", 0.4 * T), ("さかのぼって入る", 0.72 * T)]
    for k, (lab, t0) in enumerate(rows):
        y = 548 + k * 150
        out += grp(540, y + 62, pop(t, t0), card(110, y, 860, 124, txt(150, y + 82, lab, 54, BLK, "start")))
        q = prog(t, t0 + 0.4, 0.25)
        if q > 0:
            cx, cy = 890, y + 62
            out += f'<line x1="{cx-30}" y1="{cy-30}" x2="{cx-30+60*q:.1f}" y2="{cy-30+60*q:.1f}" stroke="{PNK}" stroke-width="16" stroke-linecap="round"/>'
            out += f'<line x1="{cx+30}" y1="{cy-30}" x2="{cx+30-60*q:.1f}" y2="{cy-30+60*q:.1f}" stroke="{PNK}" stroke-width="16" stroke-linecap="round"/>'
    return out


def d5(t, T):
    out = head(t, "手続きは", 96, "市区町村か年金事務所", 88)
    for k, (x, lab, col) in enumerate(((100, "市区町村", BLU), (560, "年金事務所", GRN))):
        dy = -12 * abs(math.sin(t * 5 + k * 1.2))
        out += grp(x + 210, 695, pop(t, 0.15 + k * 0.2), card(x, 550, 420, 290, office(x + 110, 548 + dy, col) + txt(x + 210, 812, lab, 54)))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["学生のころの、年金の未納。", "60歳から、うめられます。"], cap="国民年金の任意加入", draw=d0,
         sfx=[(0.0, "whoosh"), (0.4, "pop"), ("f0.55", "pop"), ("f0.55+0.3", "pop"), ("f0.55+0.6", "ding")]),
    dict(narr=["満額には、40年ぶん、480か月の納付が必要です。"], cap="40年＝480か月", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.4, "swish"), ("f0.55+0.4", "ding")]),
    dict(narr=["足りない人は、60歳から65歳まで、自分で申し込んで、はいれます。"], cap="任意加入制度", draw=d2,
         sfx=[(0.0, "whoosh")] + [(f"f{0.14*(k+1):.2f}+0.2", "pop") for k in range(5)]),
    dict(narr=["5年入ると、保険料は合計約108万円。", "年金は、ねんに約10万6千円ふえます。"], cap="5年で約108万円払う", note=NOTE, draw=d3,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), (0.6, "tick"), (0.9, "tick"), (1.2, "tick"), ("f0.5", "pop"), ("f0.5+1.2", "ding")]),
    dict(narr=["厚生年金に加入中の人や、繰上げ受給中の人は、はいれません。"], cap="申し込んだ月から加入", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.4", "pop"), ("f0.72", "pop"), ("f0.72+0.4", "drop")]),
    dict(narr=["手続きは、市区町村か、年金事務所で。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v155_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v155_ninikanyu.mp4")
