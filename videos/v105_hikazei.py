"""#105 所得税がかからないお金（非課税所得） — 所得税はすべての所得に課税するのが原則だが、
社会政策その他の見地から所得税を課さないもの（非課税所得）がある。例：
・雇用保険の失業等給付（求職者給付）…雇用保険法12条により課税されない
・健康保険の傷病手当金…非課税所得であり所得税は課されない
・遺族などの受け取る恩給・年金等（遺族年金）
・損害に基づく保険金、損害賠償金、慰謝料（事故の治療費・慰謝料・働けないことの補償など）
・心身や資産に受けた損害への見舞金（社会通念上ふさわしい金額に限る）／限度額内の通勤手当
事業の収入の代わりになる損害賠償金（商品の賠償など）は課税。
非課税所得は所得金額の計算から除かれるので、非課税の適用を受けるための手続は原則不要。
Sources (fetched 2026-12-16, 令和8年4月1日現在法令等):
国税庁 No.2011 課税される所得と非課税所得
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2011.htm
国税庁 No.1400 給与所得 Q&A（傷病手当金は非課税）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1400_qa.htm
国税庁 確定申告書等作成コーナー 雇用保険法上の求職者給付を受給している配偶者
  https://www.keisan.nta.go.jp/r6yokuaru/cat2/cat22/cat22a/cid021.html
国税庁 No.1700 加害者から治療費、慰謝料及び損害賠償金などを受け取ったとき
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1700.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKY = "#BFE0FF"


def bubble(cx, cy, r, t):
    """Protective bubble around something."""
    rr = r + 5 * math.sin(t * 6)
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{BLU}" opacity="0.22"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="none" stroke="{BLU}" stroke-width="9" stroke-dasharray="34 16" stroke-dashoffset="{-t*60:.0f}"/>')


def shield(cx, cy, s=1.0, rot=0.0):
    g = (f'<path d="M{cx} {cy-60} L{cx+52} {cy-40} L{cx+52} {cy+5} Q{cx+48} {cy+45} {cx} {cy+66} Q{cx-48} {cy+45} {cx-52} {cy+5} L{cx-52} {cy-40} Z" fill="{BLU}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<polyline points="{cx-24},{cy} {cx-6},{cy+20} {cx+26},{cy-18}" fill="none" stroke="{WHT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    return grp(cx, cy, s, g, rot=rot)


def briefcase(cx, cy):
    return (f'<rect x="{cx-28}" y="{cy-58}" width="56" height="30" rx="8" fill="none" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{cx-62}" y="{cy-36}" width="124" height="88" rx="12" fill="#8B5A2B" stroke="{BLK}" stroke-width="7"/>'
            f'<rect x="{cx-12}" y="{cy-4}" width="24" height="20" rx="4" fill="{GLD}" stroke="{BLK}" stroke-width="5"/>')


def heart(cx, cy):
    return (f'<path d="M{cx} {cy+52} Q{cx-70} {cy} {cx-58} {cy-34} Q{cx-34} {cy-66} {cx} {cy-30} Q{cx+34} {cy-66} {cx+58} {cy-34} Q{cx+70} {cy} {cx} {cy+52} Z" '
            f'fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')


def d0(t, T):
    out = head(t, "失業手当や慰謝料に", 88, "所得税は0円", 130)
    out += coin(310, 740, 72) + bubble(310, 740, 118, t)
    t0 = 0.3 * T
    u = (t - t0) / 0.9
    lunge = math.sin(math.pi * clamp(u)) if 0 < u < 1 else 0
    out += monster(820 - 270 * lunge, 740 - 10 * abs(math.sin(t * 5)), RED, t, 0.85, rot=-8 * lunge)
    out += grp(480, 640, pop(t, t0 + 0.4, 0.25) * clamp(1 - (t - t0 - 0.4) / 0.9), txt(480, 670, "ガン!", 90, PNK), rot=-10)
    out += grp(310, 935, pop(t, 0.6 * T) * (1 + 0.04 * math.sin(t * 8)), pill(310, 935, "所得税 0円", 58, 400, PNK))
    return out


def d1(t, T):
    out = head(t, "所得税はすべての所得が対象", 68, "でも例外がある", 110)
    out += f'<line x1="100" y1="900" x2="760" y2="900" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    for k in range(4):
        ph = (t * 0.45 + k / 4) % 1
        out += grp(120 + 600 * ph, 846, clamp((1 - ph) / 0.12) * clamp(ph / 0.08), coin(120 + 600 * ph, 846, 44))
    out += monster(850, 800, RED, t, 0.8)
    t0 = 0.5 * T
    out += grp(330, 660, pop(t, t0), coin(330, 660 + 8 * math.sin(t * 4), 56) + bubble(330, 660 + 8 * math.sin(t * 4), 92, t))
    out += grp(330, 560, pop(t, t0 + 0.25), "")
    out += grp(640, 640, pop(t, t0 + 0.3) * (1 + 0.04 * math.sin(t * 8)), pill(640, 640, "非課税所得", 54, 360, PNK))
    return out


def d2(t, T):
    out = head(t, "くらしを支える給付は", 84, "非課税", 150)
    items = [("失業手当", briefcase, 0.1 * T), ("傷病手当金", None, 0.36 * T), ("遺族年金", heart, 0.6 * T)]
    for k, (lab, fn, t0) in enumerate(items):
        x = 100 + k * 305
        cx = x + 135
        ic = fn(cx, 690) if fn else grp(cx, 690, 0.85, icon("hospital", cx - 65, 620))
        inner = card(x, 570, 270, 400, ic + txt(cx, 830, lab, 48 if len(lab) < 5 else 44) + pill(cx, 912, "0円", 46, 170, PNK))
        out += grp(cx, 770, pop(t, t0), inner, rot=2 * math.sin(t * 4 + k))
        out += shield(x + 232, 592 + 6 * math.sin(t * 6 + k), 0.6 * pop(t, t0 + 0.3))
    return out


def d3(t, T):
    out = head(t, "事故の治療費や慰謝料", 84, "損害賠償金も非課税", 96)
    gy = 770
    out += (f'<rect x="100" y="{gy}" width="880" height="210" rx="16" fill="#8B5A2B" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="380" y="{gy-4}" width="320" height="170" fill="#2B1A0A"/>')
    out += txt(540, gy + 105, "損害", 70, WHT)
    p = prog(t, 0.3 * T, 0.3 * T)
    h = 170 * p
    if h > 2:
        out += f'<rect x="380" y="{gy+166-h:.1f}" width="320" height="{h:.1f}" fill="{GLD}"/>'
        if p > 0.9:
            out += txt(540, gy + 105, "うめあわせ", 54, BLK)
    out += f'<line x1="100" y1="{gy}" x2="380" y2="{gy}" stroke="{BLK}" stroke-width="8"/><line x1="700" y1="{gy}" x2="980" y2="{gy}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(3):
        u = clamp((t - 0.3 * T - k * 0.25) / 0.6)
        if 0 < u < 1:
            out += coin(450 + k * 90, 560 + (gy + 100 - 560) * u * u, 38)
    out += shield(540, 650 + 6 * math.sin(t * 6), 1.25 * pop(t, 0.68 * T))
    out += grp(820, 660, pop(t, 0.68 * T + 0.2) * (1 + 0.04 * math.sin(t * 8)), pill(820, 660, "非課税", 56, 260, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし", 100, "上限つきもある", 110)
    for k, (lab, sub, t0) in enumerate((("見舞金", "ふさわしい金額まで", 0.12 * T), ("通勤手当", "限度額まで", 0.5 * T))):
        x = 100 + k * 460
        cx = x + 210
        gx, gy, gw, gh = cx - 110, 640, 220, 230
        p = prog(t, t0 + 0.3, 1.1)
        lvl = 0.92 * gh * p
        lim = 0.62 * gh
        g = txt(cx, 622, lab, 52)
        if lvl > 2:
            lo = min(lvl, lim)
            g += f'<rect x="{gx}" y="{gy+gh-lo:.1f}" width="{gw}" height="{lo:.1f}" fill="{GLD}"/>'
            if lvl > lim:
                g += f'<rect x="{gx}" y="{gy+gh-lvl:.1f}" width="{gw}" height="{lvl-lim:.1f}" fill="{PNK}"/>'
        g += (f'<path d="M{gx} {gy} L{gx} {gy+gh} L{gx+gw} {gy+gh} L{gx+gw} {gy}" fill="none" stroke="{BLK}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
              f'<line x1="{gx-40}" y1="{gy+gh-lim:.1f}" x2="{gx+gw+40}" y2="{gy+gh-lim:.1f}" stroke="{BLK}" stroke-width="7" stroke-dasharray="18 12"/>')
        g += txt(cx, 935, sub, 40, PNK)
        out += grp(cx, 765, pop(t, t0), card(x, 560, 420, 410, g))
        out += grp(cx, gy + gh - lim / 2, pop(t, t0 + 1.0), txt(cx, gy + gh - lim / 2 + 16, "非課税", 44, BLK))
    return out


def d5(t, T):
    out = head(t, "非課税のお金は", 100, "手続き原則いらない", 96)
    for k, cx in enumerate((250, 540, 830)):
        y = 690 - 22 * abs(math.sin(t * 6 + k * 0.8))
        out += grp(cx, y, pop(t, 0.25 + k * 0.15), coin(cx, y, 60) + bubble(cx, y, 96, t + k))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["失業手当や慰謝料。", "じつは、所得税はかかりません。"], cap="所得税がかからないお金", csize=58, draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.3", "swish"), ("f0.3+0.4", "drop"), ("f0.6", "ding")]),
    dict(narr=["所得税は、すべての所得にかかるのが原則。", "でも、法律でかけないと決めたお金があります。"], cap="これが「非課税所得」", draw=d1,
         sfx=[(0.0, "whoosh"), (0.6, "chomp"), ("f0.5", "pop"), ("f0.5+0.3", "ding")]),
    dict(narr=["失業手当、しょうびょう手当金、遺族年金。", "くらしを支える給付は、非課税です。"], cap="くらしを支える給付", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.36", "pop"), ("f0.6", "pop"), ("f0.6+0.3", "ding")]),
    dict(narr=["事故で受け取る治療費や慰謝料、損害賠償金も、非課税です。"], cap="損害をうめるお金", note="※事業の収入の代わりになるものは課税", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.3", "tick"), ("f0.3+0.25", "tick"), ("f0.3+0.5", "tick"), ("f0.68", "ding")]),
    dict(narr=["ただし、見舞金は、ふさわしい金額まで。", "通勤手当も、限度額までです。"], cap="上限があるものも", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.5", "pop")]),
    dict(narr=["手続きは、原則いりません。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), (0.4, "pop"), (0.55, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v105_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v105_hikazei.mp4")
