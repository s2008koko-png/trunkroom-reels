"""#054 延滞税 — 税金の納付が期限におくれると、利息に相当する延滞税がかかる。
法定納期限の翌日から納付する日までの日数に応じてかかる。
割合（令和8年1月1日〜12月31日）：納期限の翌日から2月を経過する日まで 年2.8%／その後 年9.1%。
原則は 年7.3%／年14.6% で、「延滞税特例基準割合＋1%（＋7.3%）」とのいずれか低い割合（令和7年は 2.4%／8.7%）。
振替納税で残高不足等により振替ができなかった場合も、納期限の翌日から納付日までの延滞税がかかる。
Sources (fetched 2026-11-29): 国税庁 No.9205 延滞税について https://www.nta.go.jp/taxes/shiraberu/taxanswer/osirase/9205.htm /
延滞税の割合 https://www.nta.go.jp/taxes/nozei/entaizei/keisan/entai_wariai.htm /
延滞税の計算方法 https://www.nta.go.jp/taxes/nozei/entaizei/keisan/entai.htm /
納税が遅れた場合など https://www.nta.go.jp/taxes/shiraberu/shinkoku/tebiki/2025/01/1_09.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"
NOTE = "※2026年（令和8年）中の割合・国税庁"


def cal(cx, cy, label="期限", s=1.0, col=PNK):
    """Original calendar page: 240x250 at s=1, coloured top band with two rings, big label."""
    x, y = cx - 120, cy - 125
    c = (f'<rect x="{x}" y="{y}" width="240" height="250" rx="22" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{x} {y+70} L{x} {y+22} Q{x} {y} {x+22} {y} L{x+218} {y} Q{x+240} {y} {x+240} {y+22} L{x+240} {y+70} Z" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{x+52}" y="{y-24}" width="18" height="52" rx="9" fill="{BLK}"/><rect x="{x+170}" y="{y-24}" width="18" height="52" rx="9" fill="{BLK}"/>'
         + txt(cx, cy + 82, label, 96, BLK))
    return grp(cx, cy, s, c)


def d0(t, T):
    out = head(t, "税金を払いおくれると", 76, "利息がつく", 130)
    out += cal(270, 760, "期限", pop(t, 0.1))
    t0 = 0.35 * T
    n = int(clamp((t - t0) / (0.5 * T)) * 7)
    for k in range(n):
        y = 950 - k * 44
        out += f'<ellipse cx="700" cy="{y}" rx="120" ry="34" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>'
    if n:
        out += txt(700, 950 - (n - 1) * 44 + 16, "¥", 44)
    out += grp(700, 590, pop(t, t0 + 0.2), pill(700, 590, "延滞税", 60, 320, PNK))
    out += grp(480, 770, pop(t, t0), txt(480, 800, "→", 90, BLK))
    return out


def d1(t, T):
    out = head(t, "期限の次の日から", 100, "払う日まで", 130)
    x0, x1, y = 230, 850, 800
    out += f'<line x1="130" y1="{y}" x2="950" y2="{y}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    p = clamp((t - 0.3 * T) / (0.45 * T))
    w = (x1 - x0) * p
    if w > 4:
        out += f'<rect x="{x0}" y="{y-60}" width="{w:.1f}" height="60" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
        for k in range(1, int(w // 62) + 1):
            out += f'<line x1="{x0+k*62}" y1="{y-56}" x2="{x0+k*62}" y2="{y-4}" stroke="{WHT}" stroke-width="4"/>'
    out += f'<line x1="{x0}" y1="{y-150}" x2="{x0}" y2="{y+20}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += grp(x0, y - 190, pop(t, 0.15), pill(x0, y - 190, "期限", 50, 200))
    out += grp(x1, y - 190, pop(t, 0.75 * T), pill(x1, y - 190, "払う日", 50, 240, PNK))
    if p >= 1:
        out += f'<line x1="{x1}" y1="{y-150}" x2="{x1}" y2="{y+20}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += grp(540, 920, pop(t, 0.5 * T), txt(540, 940, f"{int(round(p*10))}日分の延滞税", 64, BLK) if p < 1 else txt(540, 940, "日数分の延滞税", 64, PNK))
    return out


def d2(t, T):
    out = head(t, "2026年の割合は", 100, "2段階で上がる", 120)
    base, u = 965, 36
    h1, h2 = 2.8 * u, 9.1 * u
    p1, p2 = prog(t, 0.15 * T, 0.6), prog(t, 0.5 * T, 0.7)
    out += f'<line x1="130" y1="{base+4}" x2="950" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    if p1 > 0:
        out += f'<rect x="150" y="{base-h1*p1:.1f}" width="320" height="{h1*p1:.1f}" fill="{BLK}"/>'
    if p2 > 0:
        out += f'<rect x="470" y="{base-h2*p2:.1f}" width="460" height="{h2*p2:.1f}" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
    out += grp(310, base - h1 - 60, pop(t, 0.15 * T + 0.4), txt(310, base - h1 - 22, "年2.8%", 68, BLK))
    out += grp(310, base - h1 - 140, pop(t, 0.15 * T + 0.2), txt(310, base - h1 - 118, "2か月まで", 46, BLK))
    out += grp(700, base - h2 + 100, pop(t, 0.5 * T + 0.5), txt(700, base - h2 + 130, "年9.1%", 110, WHT))
    out += grp(700, base - h2 + 220, pop(t, 0.5 * T + 0.3), txt(700, base - h2 + 236, "2か月をこえると", 48, WHT))
    return out


def d3(t, T):
    out = head(t, "法律の原則は", 100, "7.3%と14.6%", 120)
    rows = [("2か月まで", "原則", 7.3, GRY, 0.08), ("", "2026年", 2.8, PNK, 0.5), ("そのあと", "原則", 14.6, GRY, 0.2), ("", "2026年", 9.1, PNK, 0.62)]
    for k, (grp_lab, lab, v, col, f) in enumerate(rows):
        y, t0 = 548 + k * 104 + (k // 2) * 24, f * T
        if grp_lab:
            out += grp(200, y + 30, pop(t, t0, 0.3), txt(130, y + 44, grp_lab, 40, BLK, "start"))
        out += grp(390, y + 40, pop(t, t0, 0.3), txt(450, y + 96 if grp_lab else y + 48, lab, 40, BLK if col == GRY else PNK, "end"))
        yy = y + 52 if grp_lab else y + 4
        w = v * 26
        out += hbar(470, yy, w * prog(t, t0 + 0.1, 0.5), col, 58)
        out += grp(470 + w + 80, yy + 30, pop(t, t0 + 0.45, 0.3), txt(470 + w + 16, yy + 46, f"{v}%", 46, BLK if col == GRY else PNK, "start"))
    return out


def d4(t, T):
    out = head(t, "口座振替でも", 100, "残高不足ならかかる", 100)
    out += grp(330, 590, pop(t, 0.15), txt(130, 606, "口座の残高", 50, BLK, "start"))
    t0 = 0.2 * T
    p = prog(t, t0, 1.2)
    frac = 1 - 0.62 * p
    out += f'<rect x="130" y="640" width="820" height="130" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    out += f'<rect x="134" y="644" width="{812*frac:.1f}" height="122" rx="8" fill="{GLD}"/>'
    need = 130 + 820 * 0.6
    sh = 8 * math.sin(t * 45) * (1 - clamp((t - t0 - 1.2) / 0.4)) if t > t0 + 1.2 else 0
    out += f'<rect x="{need-13+sh:.1f}" y="615" width="26" height="180" rx="6" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
    out += grp(need, 840, pop(t, 0.3), txt(need, 856, "引き落とす税額", 46, PNK))
    out += grp(540, 945, pop(t, 0.6 * T), pill(540, 945, "足りないと延滞税", 54, 560, PNK))
    return out


def d5(t, T):
    out = head(t, "税金は", 100, "期限までに納める", 110)
    for k, cx in enumerate((250, 540, 830)):
        cy = 700 - 30 * abs(math.sin(t * 6 + k * 0.9))
        out += cal(cx, cy, "✓", 0.72 * pop(t, 0.2 + k * 0.15), (PNK, BLU, GRN)[k])
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["税金の納付が期限におくれると、利息がつきます。", "名前は、延滞税。"], cap="おくれた分は延滞税", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.35", "pop")] + [(f"f{0.35+k*0.07:.2f}+0.1", "tick") for k in range(7)]),
    dict(narr=["期限の次の日から、払う日まで。", "日数の分だけ、かかります。"], cap="おくれた日数分かかる", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.3", "swish"), ("f0.75", "pop")]),
    dict(narr=["2026年は、2か月までが、ねん2.8パーセント。", "そのあとは、9.1パーセント。"], cap="2.8%から9.1%へ", note=NOTE, draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.15", "tick"), ("f0.5", "swish"), ("f0.5+0.5", "ding")]),
    dict(narr=["法律の原則は、7.3パーセントと14.6パーセント。", "いまは特例で、低めです。"], cap="いまは特例で低い割合", note=NOTE, draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.2", "tick"), ("f0.5", "pop"), ("f0.62", "pop")]),
    dict(narr=["口座振替でも、残高不足なら延滞税。", "期限の前に、残高を見よう。"], cap="残高不足でも延滞税", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.2", "drop"), ("f0.6", "pop")]),
    dict(narr=["税金は、期限までに納める。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v054_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v054_entai.mp4")
