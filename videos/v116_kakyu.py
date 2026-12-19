"""#116 加給年金（厚生年金の「家族がいる人への上のせ」）
要件：厚生年金保険の被保険者期間が20年以上ある人が、65歳到達時点で、生計を維持している配偶者（65歳未満）または
  子（18歳到達年度の末日まで／1・2級の障害のある20歳未満）がいるときに老齢厚生年金に加算。加算には届出が必要。
加給年金額（令和8年4月から）：配偶者 243,800円／1人目・2人目の子 各243,800円／3人目以降の子 各81,300円。
配偶者加給年金額の特別加算額：受給権者が昭和18年4月2日以後生まれ 179,900円 → 合計 423,700円。
配偶者が65歳になると終わり。配偶者が老齢厚生年金（被保険者期間20年以上など）や障害年金を受け取る権利があるときは支給停止。
Sources (fetched 2026-12-19; 日本年金機構 更新日2026-11-30):
日本年金機構 加給年金額と振替加算
  https://www.nenkin.go.jp/service/jukyu/seido/roureinenkin/kakyu-hurikae/20150401.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#C9CDD2"
SKIN = "#FFD9B0"


def person(cx, cy, col, s=1.0, hair="#DDD"):
    g = (f'<path d="M{cx-64} {cy+95} Q{cx-64} {cy-12} {cx} {cy-16} Q{cx+64} {cy-12} {cx+64} {cy+95} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-62}" r="42" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>'
         f'<path d="M{cx-40} {cy-74} Q{cx} {cy-128} {cx+40} {cy-74} Q{cx} {cy-98} {cx-40} {cy-74} Z" fill="{hair}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<circle cx="{cx-14}" cy="{cy-60}" r="5" fill="{BLK}"/><circle cx="{cx+14}" cy="{cy-60}" r="5" fill="{BLK}"/>'
         f'<path d="M{cx-12} {cy-44} Q{cx} {cy-36} {cx+12} {cy-44}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def pouch(cx, cy, label, s=1.0, col=BLU):
    """A money pouch with a label."""
    g = (f'<path d="M{cx-40} {cy-70} Q{cx-150} {cy+10} {cx-110} {cy+100} Q{cx} {cy+140} {cx+110} {cy+100} Q{cx+150} {cy+10} {cx+40} {cy-70} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<polygon points="{cx-52},{cy-112} {cx+52},{cy-112} {cx+36},{cy-66} {cx-36},{cy-66}" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-48}" y="{cy-78}" width="96" height="18" rx="9" fill="{GLD}" stroke="{BLK}" stroke-width="5"/>'
         + txt(cx, cy + 50, label, 60, WHT))
    return grp(cx, cy, s, g)


def plus(cx, cy, text, s=1.0, col=PNK, op=1.0, w=300):
    g = (f'<rect x="{cx-w/2}" y="{cy-52}" width="{w}" height="104" rx="52" fill="{col}" stroke="{BLK}" stroke-width="8"/>' + txt(cx, cy + 20, text, 54, WHT))
    return grp(cx, cy, s, g, op=op)


def d0(t, T):
    out = head(t, "年金にも家族手当がある", 80, "年 約42万円", 136)
    out += pouch(250, 815, "年金", 1.0 * pop(t, 0.15))
    t0 = 0.45 * T
    out += plus(300, 590, "＋約42万円", pop(t, t0) * (1 + 0.05 * math.sin(t * 8)), w=340)
    for k, (cx, col, hr) in enumerate(((680, GRN, "#DDD"), (860, RED, "#8B5A2B"))):
        out += person(cx, 790 - 12 * abs(math.sin(t * 5 + k)), col, 0.95 * pop(t, 0.25 + k * 0.15), hair=hr)
    out += grp(770, 940, pop(t, t0 + 0.4), pill(770, 940, "配偶者がいると", 42, 360))
    return out


def d1(t, T):
    out = head(t, "名前は「加給年金」", 96, "厚生年金に20年以上", 96)
    t0 = 0.3 * T
    n = 0
    for k in range(20):
        tk = t0 + k * 0.09
        on = t >= tk
        n += on
        x, y = 135 + (k % 10) * 82, 590 + (k // 10) * 110
        s = 1 + 0.25 * (1 - clamp((t - tk) / 0.2)) if on else 1
        out += grp(x + 36, y + 46, s * pop(t, 0.1 + k * 0.01, 0.2), f'<rect x="{x}" y="{y}" width="72" height="92" rx="12" fill="{BLU if on else WHT}" stroke="{BLK}" stroke-width="6"/>')
    out += grp(540, 900, pop(t, 0.3), txt(540, 935, f"{n}年", 120, PNK if n == 20 else BLK))
    return out


def d2(t, T):
    out = head(t, "65歳になったとき", 100, "65歳未満の配偶者", 106)
    out += person(260, 760, GRN, 1.05 * pop(t, 0.15))
    out += grp(260, 920, pop(t, 0.3), pill(260, 920, "本人 65歳", 44, 300, BLK, YEL))
    t0 = 0.4 * T
    out += person(800, 770 - 10 * abs(math.sin(t * 5)), RED, 1.0 * pop(t, t0), hair="#8B5A2B")
    out += grp(800, 920, pop(t, t0 + 0.2), pill(800, 920, "65歳未満", 44, 280, PNK))
    p = prog(t, t0 + 0.4, 0.6)
    if p > 0:
        out += f'<line x1="350" y1="760" x2="{350+360*p:.1f}" y2="760" stroke="{BLK}" stroke-width="10" stroke-dasharray="6 22" stroke-linecap="round"/>'
    hb = 1 + 0.1 * math.sin(t * 9)
    heart = (f'<path d="M530 800 C440 730 470 660 530 700 C590 660 620 730 530 800 Z" fill="{PNK}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    out += grp(530, 740, pop(t, t0 + 0.9) * hb, heart)
    out += grp(530, 620, pop(t, t0 + 1.1), txt(530, 632, "生計を支える", 40, BLK))
    return out


def d3(t, T):
    out = head(t, "金額は", 90, "年423,700円", 136)
    x, base, w = 170, 970, 240
    t0, t1 = 0.12 * T, 0.5 * T
    h1 = 244 * prog(t, t0, 0.7)
    h2 = 180 * prog(t, t1, 0.7)
    out += f'<line x1="{x-30}" y1="{base+4}" x2="{x+w+30}" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    if h1 > 0:
        out += f'<rect x="{x}" y="{base-h1:.1f}" width="{w}" height="{h1:.1f}" rx="8" fill="{BLU}" stroke="{BLK}" stroke-width="7"/>'
    if h2 > 0:
        out += f'<rect x="{x}" y="{base-h1-h2:.1f}" width="{w}" height="{h2:.1f}" rx="8" fill="{PNK}" stroke="{BLK}" stroke-width="7"/>'
    out += grp(700, 870, pop(t, t0 + 0.6), txt(450, 860, "加給年金", 40, BLK, "start") + txt(450, 925, "243,800円", 64, BLU, "start"))
    out += grp(700, 680, pop(t, t1 + 0.6), txt(450, 650, "＋特別加算", 40, BLK, "start") + txt(450, 715, "179,900円", 64, PNK, "start"))
    out += grp(700, 780, pop(t, t1 + 1.1), f'<line x1="450" y1="770" x2="930" y2="770" stroke="{BLK}" stroke-width="6" stroke-dasharray="10 12"/>')
    return out


def d4(t, T):
    out = head(t, "ただし", 90, "配偶者が65歳で終わり", 88)
    t0 = 0.2 * T
    steps = [(0.0, 63), (t0, 64), (0.5 * T, 65)]
    age = [a for tk, a in steps if t >= tk][-1]
    done = age == 65
    tk = [tk for tk, a in steps if t >= tk][-1]
    out += person(250, 790, RED, 1.05 * pop(t, 0.15), hair="#DDD" if done else "#8B5A2B")
    out += grp(250, 940, 1 + 0.25 * (1 - clamp((t - tk) / 0.25)), pill(250, 940, f"配偶者 {age}歳", 44, 320, PNK if done else BLK))
    out += plus(330, 610, "＋加給年金", pop(t, 0.3) * (1 if done else 1 + 0.04 * math.sin(t * 8)), col=GRY if done else PNK, w=330)
    if done:
        q = pop(t, 0.5 * T + 0.1, 0.25)
        out += grp(330, 610, q, f'<line x1="180" y1="570" x2="480" y2="650" stroke="{RED}" stroke-width="16" stroke-linecap="round"/>')
    t1 = 0.68 * T
    form = (f'<rect x="640" y="600" width="250" height="300" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="662" y="622" width="206" height="56" rx="8" fill="{BLU}"/>' + txt(765, 664, "届出", 40, WHT)
            + "".join(f'<line x1="672" y1="{720+k*46}" x2="{858-(60 if k == 3 else 0)}" y2="{720+k*46}" stroke="{BLK}" stroke-width="8" opacity="0.35" stroke-linecap="round"/>' for k in range(4)))
    out += grp(765, 750, pop(t, t1), form, rot=3 * math.sin(t * 3))
    out += grp(765, 950, pop(t, t1 + 0.3), pill(765, 950, "届け出が必要", 40, 320, BLK, YEL))
    return out


def d5(t, T):
    out = head(t, "年金の額は", 100, "家族でも変わる", 120)
    out += pouch(240, 700, "年金", 0.72 * pop(t, 0.2))
    for k, (cx, col, hr) in enumerate(((560, GRN, "#DDD"), (720, RED, "#8B5A2B"))):
        out += person(cx, 720 - 16 * abs(math.sin(t * 6 + k)), col, 0.8 * pop(t, 0.3 + k * 0.12), hair=hr)
    out += plus(880, 690, "＋", 0.9 * pop(t, 0.5) * (1 + 0.06 * math.sin(t * 8)), w=110)
    return out + follow(t, 0.45 * T)


N8 = "※令和8年度・昭和18年4月2日以後生まれ"
SCENES = [
    dict(narr=["年金にも、家族手当のようなものがある。", "配偶者がいると、ねんおよそ42万円。"], cap="年金の上のせ", note=N8, draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
    dict(narr=["名前は、加給年金。", "厚生年金に20年以上入った人が対象。"], cap="厚生年金に20年以上", draw=d1,
         sfx=[(0.0, "whoosh")] + [(f"f0.3+{k*0.18:.2f}", "tick") for k in range(10)] + [("f0.3+1.9", "ding")]),
    dict(narr=["65歳のとき、65歳未満の配偶者を支えていると、上のせ。"], cap="65歳未満の配偶者がいる", note="※18歳年度末までの子も対象", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "pop"), ("f0.4+0.9", "ding")]),
    dict(narr=["金額は、ねん24万3800円。", "特別加算をたすと、42万3700円。"], cap="243,800＋179,900円", note=N8, draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.12", "drop"), ("f0.5", "drop"), ("f0.5+1.1", "ding")]),
    dict(narr=["ただし、配偶者が65歳になると終わり。", "届け出も必要です。"], cap="65歳で終わり・届出も", note="※配偶者の年金によっては止まる", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.2", "tick"), ("f0.5", "chomp"), ("f0.68", "pop")]),
    dict(narr=["年金の額は、家族でも変わる。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v116_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v116_kakyu.mp4")
