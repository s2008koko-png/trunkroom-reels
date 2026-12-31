"""#152 ふるさと納税のあとに引っ越したら（ワンストップ特例の変更の届出・翌年1月10日まで）
総務省「ワンストップ特例を申請する皆様へ」:
・ワンストップ特例を申請した後で、住所地の市町村外へ転居するなど申請書の記載事項に変更がある場合には、
  寄附した翌年の1月10日までに申請先に届け出れば特例が適用される。
・特例が適用されない場合：寄附した翌年の1月1日の住所地が申請書に記載された市町村でなくなったにもかかわらず、変更の届出がされていない
  ／確定申告をした、又は住民税の申告をした／6団体以上にワンストップ特例を申請した。
・適用されない場合は、確定申告において、ふるさと納税に係る寄附金を申告する必要がある。
総務省「ふるさと納税の流れ」:
・ワンストップ特例＝確定申告の不要な給与所得者等で、ふるさと納税先の自治体数が5団体以内。
・所得税からの控除は行われず、全額が翌年度分の住民税から控除される。
総務省「ふるさと納税ワンストップ特例の取扱いについて」:
・申告特例対象年の翌年1月10日までは申告特例申請事項変更届出書が提出される可能性がある。
Sources (fetched 2026-12-31 JST):
https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/furusato/file/20160818.pdf
https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/furusato/mechanism/procedure.html
https://www.soumu.go.jp/main_content/000362730.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#D8D8D8"
NOTE = "※ほかの市町村へ引っ越した場合"


def truck(cx, cy, t):
    b = 4 * abs(math.sin(t * 12))
    y = cy - b
    return (f'<rect x="{cx-95}" y="{y-80:.1f}" width="130" height="90" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
            f'<path d="M{cx+35} {y-50:.1f} L{cx+75} {y-50:.1f} L{cx+98} {y-18:.1f} L{cx+98} {y+10:.1f} L{cx+35} {y+10:.1f} Z" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="{cx-70}" y="{y-58:.1f}" width="80" height="14" rx="6" fill="{BLU}"/>'
            f'<circle cx="{cx-55}" cy="{cy+12}" r="22" fill="{BLK}"/><circle cx="{cx-55}" cy="{cy+12}" r="8" fill="{WHT}"/>'
            f'<circle cx="{cx+62}" cy="{cy+12}" r="22" fill="{BLK}"/><circle cx="{cx+62}" cy="{cy+12}" r="8" fill="{WHT}"/>')


def cal(cx, cy, t=None):
    """Calendar page 1月 / 10 centred at (cx, cy), 220x230."""
    x, y = cx - 110, cy - 115
    out = (f'<rect x="{x}" y="{y}" width="220" height="230" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
           f'<path d="M{x} {y+72} L{x} {y+18} Q{x} {y} {x+18} {y} L{x+202} {y} Q{x+220} {y} {x+220} {y+18} L{x+220} {y+72} Z" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
           + txt(cx, y + 56, "1月", 50, WHT) + txt(cx, y + 196, "10", 120))
    if t is not None:
        out += f'<circle cx="{cx}" cy="{y+152}" r="{84+5*math.sin(t*8):.1f}" fill="none" stroke="{PNK}" stroke-width="10"/>'
    return out


def hall(x, y):
    """Town hall 200x190."""
    out = (f'<rect x="{x}" y="{y+70}" width="200" height="120" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
           f'<polygon points="{x-14},{y+72} {x+100},{y+14} {x+214},{y+72}" fill="{GRN}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
           f'<line x1="{x+100}" y1="{y+14}" x2="{x+100}" y2="{y-30}" stroke="{BLK}" stroke-width="6"/><polygon points="{x+100},{y-30} {x+140},{y-18} {x+100},{y-6}" fill="{PNK}" stroke="{BLK}" stroke-width="4"/>')
    for k in range(4):
        out += f'<rect x="{x+22+k*46}" y="{y+90}" width="18" height="100" fill="{GRY}" stroke="{BLK}" stroke-width="5"/>'
    return out


def envelope(cx, cy, rot=0.0):
    e = (f'<rect x="{cx-70}" y="{cy-46}" width="140" height="92" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
         f'<path d="M{cx-66} {cy-42} L{cx} {cy+8} L{cx+66} {cy-42}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')
    return grp(cx, cy, 1, e, rot=rot)


def big(kind, x, y, s=1.4):
    return grp(x + 65, y + 70, s, icon(kind, x, y))


def d0(t, T):
    out = head(t, "ふるさと納税のあと引っ越し", 68, "1月10日までに届け出", 94)
    out += grp(195, 640, pop(t, 0.05), big("house", 130, 570, 1.25)) + grp(885, 640, pop(t, 0.1), big("house", 820, 570, 1.25))
    out += f'<line x1="110" y1="738" x2="970" y2="738" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    p = prog(t, 0.3, 0.55 * T)
    out += grp(540, 690, pop(t, 0.2), truck(330 + 320 * p, 700, t if p < 1 else 0))
    t1 = 0.55 * T
    out += grp(220, 880, pop(t, t1), cal(220, 880, t))
    out += grp(660, 810, pop(t, t1 + 0.2), pill(660, 810, "寄附した翌年", 50, 420))
    return out + grp(660, 920, pop(t, t1 + 0.4) * (1 + 0.03 * math.sin(t * 8)), txt(660, 962, "1月10日", 116, PNK))


def d1(t, T):
    out = head(t, "ワンストップ特例は", 84, "住民税から引くしくみ", 90)
    out += grp(195, 620, pop(t, 0.1), icon("wallet", 130, 550)) + grp(860, 640, pop(t, 0.15), hall(760, 560))
    p = prog(t, 0.4, 1.0)
    cx = 300 + 420 * p
    out += grp(cx, 640, pop(t, 0.4, 0.2) * (1 - clamp((p - 0.9) * 10)), coin(cx, 640 - 50 * math.sin(math.pi * p), 44))
    out += grp(500, 590, pop(t, 0.5), txt(500, 580, "寄附", 44))
    t1 = 0.5 * T
    out += grp(300, 815, pop(t, t1 - 0.2), txt(130, 822, "次の年の住民税", 46, BLK, "start"))
    q = prog(t, t1 + 0.3, 0.9)
    w = 760 - 250 * q
    out += hbar(130, 845, w, BLU, 90)
    if q > 0:
        out += f'<rect x="{130+w:.1f}" y="845" width="{760-w:.1f}" height="90" rx="8" fill="none" stroke="{PNK}" stroke-width="6" stroke-dasharray="16 10"/>'
        out += grp(765, 890, pop(t, t1 + 1.0), txt(765, 908, "控除", 52, PNK))
    return out + grp(500, 715, pop(t, 0.25 * T), pill(500, 715, "確定申告なし", 42, 320, PNK))


def d2(t, T):
    out = head(t, "住所が変わったら", 84, "変更を届け出る", 116)
    f = f'<rect x="110" y="560" width="470" height="420" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(345, 640, "申請書", 60)
    f += txt(150, 730, "住所", 44, BLK, "start") + f'<rect x="270" y="694" width="270" height="46" rx="8" fill="{GRY}"/>'
    t1 = 0.3 * T
    s = prog(t, t1, 0.4)
    if s > 0:
        f += f'<line x1="255" y1="717" x2="{255+300*s:.1f}" y2="717" stroke="{PNK}" stroke-width="12" stroke-linecap="round"/>'
    out += grp(345, 770, pop(t, 0.1), f)
    out += grp(405, 820, pop(t, t1 + 0.5), f'<rect x="150" y="790" width="390" height="64" rx="10" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>' + txt(345, 838, "新しい住所", 44, WHT))
    out += grp(345, 920, pop(t, t1 + 0.8), txt(345, 936, "変更届", 50, PNK))
    t2 = 0.6 * T
    out += grp(790, 700, pop(t, t2), cal(790, 700, t))
    return out + grp(790, 900, pop(t, t2 + 0.3), pill(790, 900, "この日まで", 50, 340, PNK))


def d3(t, T):
    out = head(t, "届け出る先は", 84, "寄附先の自治体", 116)
    out += grp(195, 720, pop(t, 0.1), big("house", 130, 640, 1.3)) + grp(820, 700, pop(t, 0.15), grp(820, 700, 1.3, hall(720, 610)))
    out += grp(195, 930, pop(t, 0.3), pill(195, 930, "あなた", 44, 210, BLU)) + grp(790, 930, pop(t, 0.4), pill(790, 930, "申請書を出した先", 44, 400, PNK))
    T0, D = 0.3 * T, 1.3
    if t > T0:
        p = ((t - T0) % (D + 0.4)) / D
        if p <= 1:
            e = 1 - (1 - p) ** 2
            out += envelope(300 + 380 * e, 720 - 150 * math.sin(math.pi * e), rot=-12 + 24 * e)
    return out


def d4(t, T):
    out = head(t, "届け出がもれたときは", 80, "確定申告で申告", 116)
    out += grp(280, 730, pop(t, 0.1), card(100, 590, 360, 280, txt(280, 700, "ワンストップ", 50) + txt(280, 780, "特例", 60)))
    t1 = 0.25 * T
    q = prog(t, t1, 0.3)
    if q > 0:
        out += f'<line x1="130" y1="620" x2="{130+300*q:.1f}" y2="{620+220*q:.1f}" stroke="{PNK}" stroke-width="18" stroke-linecap="round" opacity="0.8"/>'
        out += f'<line x1="430" y1="620" x2="{430-300*q:.1f}" y2="{620+220*q:.1f}" stroke="{PNK}" stroke-width="18" stroke-linecap="round" opacity="0.8"/>'
    t2 = 0.5 * T
    a = prog(t, t2 - 0.3, 0.4)
    if a > 0:
        out += f'<line x1="480" y1="730" x2="{480+70*a:.1f}" y2="730" stroke="{BLK}" stroke-width="16" stroke-linecap="round"/>'
        out += grp(570, 730, pop(t, t2 - 0.1, 0.2), f'<polygon points="550,696 596,730 550,764" fill="{BLK}"/>')
    chk = f'<path d="M700 800 L740 838 L810 760" fill="none" stroke="{GRN}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
    out += grp(800, 730, pop(t, t2), card(620, 590, 360, 280, txt(800, 700, "確定申告", 62))) + grp(755, 800, pop(t, t2 + 0.4), chk)
    return out + grp(540, 945, pop(t, t2 + 0.6) * (1 + 0.03 * math.sin(t * 8)), pill(540, 945, "寄附を申告する", 52, 520, PNK))


def d5(t, T):
    out = head(t, "引っ越したら", 88, "1月10日までに届け出", 94)
    out += grp(195, 640, pop(t, 0.1), big("house", 130, 570, 1.1)) + grp(885, 640, pop(t, 0.15), big("house", 820, 570, 1.1))
    out += f'<line x1="110" y1="780" x2="970" y2="780" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    x = 540 + 160 * math.sin(t * 1.6)
    out += grp(540, 720, pop(t, 0.25), truck(x, 742, t))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["ふるさと納税のあとに、引っ越した人。", "届け出を忘れると、ワンストップ特例が、使えなくなります。"], cap="届け出は翌年1月10日まで", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.55", "pop"), ("f0.55+0.4", "ding")]),
    dict(narr=["ワンストップ特例は、確定申告なしで、次の年の住民税から、引いてもらうしくみ。"], cap="住民税から引くしくみ", draw=d1,
         sfx=[(0.0, "whoosh"), (0.4, "swish"), ("f0.25", "pop"), ("f0.5+0.3", "drop"), ("f0.5+1.0", "ding")]),
    dict(narr=["申請書に書いた住所が変わったら、寄附した次の年の、1月10日までに、変更を届け出ます。"], cap="住所が変わったら届け出", note=NOTE, draw=d2,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.3", "tick"), ("f0.3+0.5", "pop"), ("f0.6", "ding")]),
    dict(narr=["届け出る先は、申請書を出した、寄附先の自治体です。"], cap="届け出る先は寄附先", draw=d3,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.3", "swish"), ("f0.3+1.3", "ding")]),
    dict(narr=["届け出がもれたときは、確定申告で、寄附を申告します。"], cap="もれたら確定申告で申告", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.25", "drop"), ("f0.5", "pop"), ("f0.5+0.4", "ding")]),
    dict(narr=["引っ越したら、1月10日までに届け出。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), (0.25, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v152_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v152_onestophenko.mp4")
