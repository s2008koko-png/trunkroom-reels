"""#113 確定申告をまちがえたら（更正の請求は5年・修正申告・自主的なら過少申告加算税なし・5%/10%）
税額を多く申告していた：更正の請求書を税務署長へ。原則 法定申告期限から5年以内。
  税務署が内容を調べ、正当と認めると減額更正→納めすぎた税金が還付される。
税額を少なく申告していた：修正申告。なるべく早く。新たに納める税金＋延滞税。
過少申告加算税：調査の通知前に自主的に修正申告→かからない。
  調査通知後〜更正の予知前→5%（当初申告税額と50万円のいずれか多い額を超える部分は10%）。
  調査を受けた後の修正申告・更正→10%（同 超える部分は15%）。
Sources (fetched 2026-12-18; 令和8年4月1日現在法令等):
国税庁 No.2026 確定申告を間違えたとき
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2026.htm
国税庁 申告が間違っていた場合
  https://www.nta.go.jp/taxes/shiraberu/shinkoku/qa/07.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#C9CDD2"


def sheet(cx, cy, title, s=1.0, rot=0.0, col=PNK, mark=None):
    """A tax-return form. mark: 'x' (mistake) or 'o' (fixed)."""
    g = (f'<rect x="{cx-115}" y="{cy-145}" width="230" height="290" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-93}" y="{cy-123}" width="186" height="52" rx="8" fill="{col}"/>' + txt(cx, cy - 84, title, 34, WHT))
    for k in range(4):
        g += f'<line x1="{cx-84}" y1="{cy-34+k*44}" x2="{cx+84-(56 if k == 3 else 0)}" y2="{cy-34+k*44}" stroke="{BLK}" stroke-width="8" opacity="0.35" stroke-linecap="round"/>'
    if mark == "x":
        g += (f'<line x1="{cx-50}" y1="{cy-10}" x2="{cx+50}" y2="{cy+90}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>'
              f'<line x1="{cx+50}" y1="{cy-10}" x2="{cx-50}" y2="{cy+90}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>')
    if mark == "o":
        g += f'<circle cx="{cx}" cy="{cy+40}" r="54" fill="none" stroke="{GRN}" stroke-width="18"/>'
    return grp(cx, cy, s, g, rot=rot)


def office(cx, cy, s=1.0):
    """Tax office: pillared building."""
    g = (f'<polygon points="{cx-120},{cy-50} {cx},{cy-120} {cx+120},{cy-50}" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-105}" y="{cy-50}" width="210" height="150" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    for dx in (-70, -24, 22, 68):
        g += f'<rect x="{cx+dx-9}" y="{cy-30}" width="18" height="110" fill="{BLK}" opacity="0.8"/>'
    g += f'<rect x="{cx-125}" y="{cy+92}" width="250" height="24" rx="6" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "確定申告の払いすぎ", 96, "5年間 取り戻せる", 106)
    out += sheet(220, 740, "確定申告", 1.0, rot=3 * math.sin(t * 3), mark="x" if t < 0.4 * T else "o")
    t0 = 0.4 * T
    for k in range(5):
        tk = t0 + k * 0.22
        on = t >= tk
        s = 1 + 0.2 * (1 - clamp((t - tk) / 0.25)) if on else 1
        x = 400 + k * 116
        out += grp(x + 52, 690, s, f'<rect x="{x}" y="630" width="104" height="120" rx="14" fill="{GLD if on else WHT}" stroke="{BLK}" stroke-width="7"/>'
                   + txt(x + 52, 712, f"{k+1}", 64, BLK))
    out += grp(690, 590, pop(t, 0.2), txt(690, 602, "申告の期限から", 42, BLK))
    out += grp(690, 860, pop(t, t0 + 1.1) * (1 + 0.03 * math.sin(t * 8)), pill(690, 860, "5年以内", 70, 380, PNK))
    return out


def d1(t, T):
    out = head(t, "払いすぎたときは", 96, "更正の請求", 136)
    out += office(790, 730, pop(t, 0.15))
    out += grp(790, 900, pop(t, 0.3), pill(790, 900, "税務署", 44, 220))
    t0 = 0.15 * T
    p = prog(t, t0, 0.8)
    out += sheet(200 + 330 * p, 730 - 90 * math.sin(math.pi * p), "請求書", 0.62 * (1 - 0.35 * p) * pop(t, 0.2), rot=-8 * p, col=GRN) if p < 1 else ""
    t1 = 0.55 * T
    if t > t1:
        for k in range(3):
            if (t - t1) * 0.8 < k / 3:
                continue
            ph = ((t - t1) * 0.8 - k / 3) % 1
            out += coin(660 - 400 * ph, 800 - 130 * math.sin(math.pi * ph), 40)
    out += grp(250, 930, pop(t, t1 + 0.3), pill(250, 930, "もどる", 50, 240, PNK))
    out += grp(300, 600, pop(t, t0 + 0.9), pill(300, 600, "認められると", 42, 330, BLK, YEL))
    return out


def d2(t, T):
    out = head(t, "少なかったときは", 96, "修正申告", 140)
    t0 = 0.3 * T
    p = prog(t, t0, 1.0)
    out += sheet(210, 760, "修正申告", 0.9 * pop(t, 0.15), rot=3 * math.sin(t * 3), col=BLU)
    out += f'<rect x="420" y="660" width="520" height="100" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    out += hbar(420, 660, 340, GLD, 100)
    out += hbar(760, 660, 180 * p, PNK, 100)
    out += grp(590, 620, pop(t, 0.25), txt(590, 632, "納めた税金", 40, BLK))
    out += grp(850, 620, pop(t, t0), txt(850, 632, "不足", 44, PNK))
    out += grp(680, 860, pop(t, t0 + 0.9) * (1 + 0.03 * math.sin(t * 8)), pill(680, 860, "足りない分を納める", 46, 500, BLK, YEL))
    return out


def d3(t, T):
    out = head(t, "調査の知らせの前に直せば", 72, "加算税は0%", 130)
    out += office(800, 720, 0.9 * pop(t, 0.15))
    # the letter from the office has NOT left yet; the fixed form goes first
    env = (f'<rect x="745" y="880" width="110" height="74" rx="8" fill="{GRY}" stroke="{BLK}" stroke-width="6"/>'
           f'<path d="M745 884 L800 922 L855 884" fill="none" stroke="{BLK}" stroke-width="5"/>')
    out += grp(800, 917, pop(t, 0.4), env, rot=4 * math.sin(t * 6))
    out += grp(905, 955, pop(t, 0.5), txt(800, 990, "知らせ（まだ）", 30, BLK))
    t0 = 0.3 * T
    p = prog(t, t0, 0.8)
    out += sheet(210 + 200 * p, 715 - 70 * math.sin(math.pi * p), "修正申告", 0.8 * pop(t, 0.2), rot=-5 * p, col=BLU, mark="o" if p >= 1 else None)
    out += grp(400, 940, pop(t, t0 + 0.8) * (1 + 0.05 * math.sin(t * 9)), pill(400, 940, "上のせ 0%", 56, 380, GRN))
    return out


def d4(t, T):
    out = head(t, "おそくなるほど", 100, "上のせが増える", 116)
    vals = [(0, "0%", GRN, "知らせの前"), (5, "5%", GLD, "知らせの後"), (10, "10%", RED, "調査の後")]
    base = 880
    out += f'<line x1="130" y1="{base+4}" x2="950" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for k, (v, lab, col, when) in enumerate(vals):
        tk = 0.12 * T + k * 0.25 * T
        p = prog(t, tk, 0.5)
        if p <= 0:
            continue
        cx = 260 + k * 280
        h = max(10, v * 22) * p
        out += f'<rect x="{cx-80}" y="{base-h:.1f}" width="160" height="{h:.1f}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
        out += grp(cx, base - h - 40, pop(t, tk + 0.3, 0.25), txt(cx, base - h - 22, lab, 76, BLK))
        out += grp(cx, base + 60, pop(t, tk, 0.3), pill(cx, base + 60, when, 34, 240))
    return out


def d5(t, T):
    out = head(t, "まちがいに気づいたら", 86, "早めに直す", 136)
    out += sheet(260, 700 - 14 * abs(math.sin(t * 5)), "確定申告", 0.8 * pop(t, 0.2), rot=-4, mark="o")
    out += office(800, 690, 0.8 * pop(t, 0.3))
    for k in range(2):
        out += grp(480 + k * 110, 700, pop(t, 0.4 + k * 0.12), coin(480 + k * 110, 700 - 20 * abs(math.sin(t * 6 + k)), 40))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["確定申告で税金を払いすぎても、5年間は取り戻す手続きができます。"], cap="払いすぎは5年以内", note="※所得税・法定申告期限から5年以内", draw=d0,
         sfx=[(0.0, "whoosh"), (0.2, "pop")] + [(f"f0.4+{k*0.22:.2f}", "tick") for k in range(5)] + [("f0.4+1.1", "ding")]),
    dict(narr=["払いすぎたときは、更正の請求。", "税務署が認めると、お金が戻ります。"], cap="更正の請求", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.15", "swish"), ("f0.55", "tick"), ("f0.55+0.3", "ding")]),
    dict(narr=["少なく払っていたときは、修正申告。", "足りない分を納めます。"], cap="少ないときは修正申告", note="※延滞税もかかる", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "drop"), ("f0.3+0.9", "pop")]),
    dict(narr=["調査の知らせが来る前に、自分で直せば、加算税はかかりません。"], cap="自分から直せば加算税なし", note="※過少申告加算税の場合", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "swish"), ("f0.3+0.8", "ding")]),
    dict(narr=["知らせのあとだと5パーセント、調査のあとだと10パーセントが上のせです。"], cap="0%→5%→10%", note="※税額が大きい部分はさらに高い率", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "tick"), ("f0.37", "tick"), ("f0.62", "chomp")]),
    dict(narr=["まちがいに気づいたら、早めに直す。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v113_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v113_machigai.mp4")
