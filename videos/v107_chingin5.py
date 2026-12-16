"""#107 給料の払い方 5つのルール（賃金支払いの5原則） — 労働基準法24条。
①通貨払：通貨で支払う（実物給与を禁じたもの）
②直接払：労働者本人以外の者に支払うことを禁止（使者に支払うことは差し支えない）
③全額払：一部を留保・控除することを禁止。ただし所得税の源泉徴収など公益上の必要があるものや、
  法令に別段の定めがある場合・労使の自主的な協定がある場合は一部控除が認められる
④毎月払：毎月1回以上　⑤一定期日払：決まった期日に
Sources (fetched 2026-12-16):
厚生労働省 賃金の支払方法に関する法律上の定めについて教えて下さい。
  https://www.mhlw.go.jp/bunya/roudoukijun/faq_kijyungyosei05.html
厚生労働省 賃金関係（労働基準法24条：賃金は、通貨で、直接労働者に、その全額を支払わなければならない）
  https://www.mhlw.go.jp/bunya/roudoukijun/roudoujouken02/chingin.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

BRN, SKIN, GRY = "#C98B4B", "#FFD9B0", "#9AA0A6"


def office(cx, cy, s=1.0):
    """Company building ~170 wide, 220 tall, centred."""
    g = f'<rect x="{cx-85}" y="{cy-110}" width="170" height="220" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(3):
        for c in range(3):
            g += f'<rect x="{cx-62+c*46}" y="{cy-88+r*48}" width="30" height="30" fill="{BLU}" stroke="{BLK}" stroke-width="4"/>'
    g += f'<rect x="{cx-22}" y="{cy+58}" width="44" height="52" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def person(cx, cy, col=GRN, s=1.0, rot=0.0):
    """Simple worker: head + body, ~150 wide, 230 tall, centred."""
    g = (f'<path d="M{cx-72} {cy+115} L{cx-72} {cy+30} Q{cx-72} {cy-18} {cx} {cy-18} Q{cx+72} {cy-18} {cx+72} {cy+30} L{cx+72} {cy+115} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-62}" r="52" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-18}" cy="{cy-66}" r="6" fill="{BLK}"/><circle cx="{cx+18}" cy="{cy-66}" r="6" fill="{BLK}"/>'
         f'<path d="M{cx-16} {cy-44} Q{cx} {cy-32} {cx+16} {cy-44}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    return grp(cx, cy, s, g, rot=rot)


def crate(cx, cy, s=1.0, rot=0.0):
    g = (f'<rect x="{cx-62}" y="{cy-52}" width="124" height="104" rx="8" fill="{BRN}" stroke="{BLK}" stroke-width="7"/>'
         f'<rect x="{cx-14}" y="{cy-52}" width="28" height="104" fill="{WHT}" opacity="0.6"/>'
         f'<line x1="{cx-62}" y1="{cy-14}" x2="{cx+62}" y2="{cy-14}" stroke="{BLK}" stroke-width="6"/>')
    return grp(cx, cy, s, g, rot=rot)


def cross(cx, cy, r=70, w=24):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{PNK}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{PNK}" stroke-width="{w}" stroke-linecap="round"/>')


def scissors(cx, cy, op_, rot=0.0):
    """Scissors pointing left; op_ 0..1 = how open."""
    a = 8 + 16 * op_
    g = ""
    for sg in (1, -1):
        g += (f'<g transform="rotate({sg*a:.1f} {cx} {cy})">'
              f'<polygon points="{cx-150},{cy} {cx},{cy-13} {cx+40},{cy} {cx},{cy+13}" fill="#DDD" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
              f'<circle cx="{cx+78}" cy="{cy+sg*4}" r="34" fill="none" stroke="{PNK}" stroke-width="16"/></g>')
    g += f'<circle cx="{cx}" cy="{cy}" r="9" fill="{BLK}"/>'
    return grp(cx, cy, 1, g, rot=rot)


def cal(cx, cy, month, s=1.0):
    g = (f'<rect x="{cx-95}" y="{cy-120}" width="190" height="240" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
         f'<path d="M{cx-95} {cy-58} L{cx-95} {cy-104} Q{cx-95} {cy-120} {cx-79} {cy-120} L{cx+79} {cy-120} Q{cx+95} {cy-120} {cx+95} {cy-104} L{cx+95} {cy-58} Z" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         + txt(cx, cy - 73, month, 42, WHT) + txt(cx, cy + 10, "25日", 56, BLK))
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "給料を商品で払う", 100, "それ 原則ダメ", 130)
    out += office(190, 730) + person(880, 740 - 6 * abs(math.sin(t * 5)))
    t0 = 0.12 * T
    p = prog(t, t0, 0.9)
    bx = 330 + 250 * p
    out += crate(bx, 780 - 60 * math.sin(math.pi * p), 1.2, rot=-8 + 8 * p)
    t1 = 0.45 * T
    out += grp(bx, 780, pop(t, t1) * (1 + 0.04 * math.sin(t * 9)), cross(bx, 780, 80, 28))
    out += grp(540, 938, pop(t, 0.7 * T) * (1 + 0.03 * math.sin(t * 8)), pill(540, 938, "お金で払うのが原則", 54, 600, PNK))
    return out


def d1(t, T):
    out = head(t, "給料の払い方 5つのルール", 70, "お金で 本人に直接", 100, tb=0.35 * T)
    out += office(190, 730) + person(540, 770, GRY, 0.85) + person(880, 730 - 6 * abs(math.sin(t * 5)))
    ph = clamp(((t - 0.3 * T) % 1.6) / 1.1) if t > 0.3 * T else 0
    out += coin(300 + 480 * ph, 700 - 170 * math.sin(math.pi * ph), 46)
    out += grp(540, 760, pop(t, 0.62 * T), cross(540, 760, 62, 22))
    out += grp(300, 935, pop(t, 0.3 * T) * (1 + 0.03 * math.sin(t * 8)), pill(300, 935, "① お金で", 48, 330, PNK))
    out += grp(730, 935, pop(t, 0.62 * T) * (1 + 0.03 * math.sin(t * 8 + 1)), pill(730, 935, "② 本人に直接", 48, 420, PNK))
    return out


def d2(t, T):
    out = head(t, "3つめは", 100, "全額を払う", 140)
    g, _ = gauge(t, 999, 1.0, y=585, h=120)
    out += grp(540, 645, pop(t, 0.15), g)
    out += grp(540, 645, pop(t, 0.45), txt(540, 668, "給料 全額", 60, BLK))
    t0 = 0.4 * T
    u = (t - t0) / 1.0
    lunge = math.sin(math.pi * clamp(u)) if u > 0 else 0
    sx = 870 - 170 * lunge
    out += scissors(sx, 800, abs(math.sin(t * 10)), rot=18) if t > 0.2 else ""
    out += grp(sx - 40, 800, pop(t, t0 + 0.5), cross(sx - 40, 800, 62, 22))
    out += grp(540, 925, pop(t, t0 + 0.7) * (1 + 0.03 * math.sin(t * 8)), pill(540, 925, "勝手な天引きはダメ", 50, 560, PNK))
    return out


def d3(t, T):
    out = head(t, "4つめ・5つめ", 100, "毎月1回以上 決まった日", 82)
    step = 0.6 * T / 4
    for k in range(4):
        cx, t0 = 195 + k * 230, 0.15 + k * step
        out += cal(cx, 700, f"{k+1}月", pop(t, t0))
        cy = 895 - 14 * abs(math.sin(t * 6 + k))
        out += grp(cx, cy, pop(t, t0 + 0.3), coin(cx, cy, 50))
    return out


def d4(t, T):
    out = head(t, "ただし", 100, "税金などの天引きはOK", 84)
    g, _ = gauge(t, 0.3 * T, 0.8, y=565, h=105)
    out += grp(540, 617, pop(t, 0.1), g)
    for k, (cx, col, name) in enumerate(((230, RED, "所得税"), (540, BLU, "住民税"), (850, GRN, "社会保険料"))):
        t0 = 0.3 * T + k * 0.3
        out += monster(cx, 780 - 10 * abs(math.sin(t * 5 + k)), col, t + k * 0.3, 0.5 * pop(t, t0))
        out += grp(cx, 925, pop(t, t0 + 0.2), pill(cx, 925, name, 42, 270))
    return out


def d5(t, T):
    out = head(t, "給料明細を", 100, "いちど見てみよう", 104)
    r = 4 * math.sin(t * 4)
    s = (f'<rect x="210" y="570" width="260" height="270" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="234" y="592" width="212" height="46" rx="8" fill="{PNK}"/>' + txt(340, 628, "給料明細", 36, WHT))
    for k in range(4):
        s += f'<line x1="240" y1="{676+k*40}" x2="{440-(50 if k == 3 else 0)}" y2="{676+k*40}" stroke="{BLK}" stroke-width="8" opacity="0.4" stroke-linecap="round"/>'
    out += grp(340, 705, pop(t, 0.2), s, rot=r)
    for k in range(3):
        cx = 600 + k * 130
        y = 700 - 22 * abs(math.sin(t * 6 + k * 0.8))
        out += grp(cx, y, pop(t, 0.35 + k * 0.12), coin(cx, y, 52))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["給料を、会社の商品で払う。", "それ、原則ダメです。"], cap="給料には5つのルール", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.12", "swish"), ("f0.45", "drop"), ("f0.7", "ding")]),
    dict(narr=["給料の払い方には、法律で5つのルール。", "まず、お金で、本人に直接払う。"], cap="お金で・本人に直接", note="※労働基準法 第24条", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.3", "pop"), ("f0.62", "pop"), ("f0.62+0.1", "tick")]),
    dict(narr=["3つめは、全額を払う。", "会社が勝手に差し引くのは、ダメ。"], cap="勝手な天引きはダメ", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "swish"), ("f0.4+0.5", "drop"), ("f0.4+0.7", "ding")]),
    dict(narr=["のこりの2つ。", "毎月1回以上、決まった日に払う。"], cap="毎月・決まった日に", note="※支払日は会社ごとに決まっています", draw=d3,
         sfx=[(0.0, "whoosh")] + [(f"f{0.6*k/4:.3f}+0.15", "pop") for k in range(4)]),
    dict(narr=["ただし、税金や社会保険料の天引きは、法律で認められています。"], cap="税や社会保険料は別", note="※法令の定めや労使協定がある場合", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.3", "drop"), ("f0.3+0.1", "pop"), ("f0.3+0.4", "pop"), ("f0.3+0.7", "pop")]),
    dict(narr=["給料明細を、いちど見てみよう。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v107_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v107_chingin5.mp4")
