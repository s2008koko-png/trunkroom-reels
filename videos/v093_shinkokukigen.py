"""#093 確定申告の期限 — 令和8年分の所得税等の確定申告：申告期限及び納期限は令和9年3月15日(月)。窓口での相談及び申告書の受付は
令和9年2月16日(火)から。還付申告の受付は令和9年2月15日(月)以前でも行える。大部分の給与所得者は年末調整で所得税額が確定し
納税も完了するので確定申告の必要はない。期限後申告などの場合は無申告加算税、法定納期限の翌日から延滞税がかかる場合がある。
e-Taxはインターネットで申告でき、スマートフォンでも申告書の作成・送信ができる。
Sources (fetched 2026-12-12):
国税庁 暮らしの税情報 申告と納税（令和8年分の申告期限・納期限）
  https://www.nta.go.jp/publication/pamph/koho/kurashi/html/06_1.htm
国税庁 No.1900 給与所得者で確定申告が必要な人
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1900.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def cal(cx, cy, month, day, w=300, col=PNK):
    """Tear-off calendar page: coloured strip with the month, big day number."""
    h = w * 1.1
    x, y = cx - w / 2, cy - h / 2
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{WHT}" stroke="{BLK}" stroke-width="9"/>'
    g += f'<path d="M{x+4} {y+h*0.3} L{x+4} {y+26} Q{x+4} {y+4} {x+26} {y+4} L{x+w-26} {y+4} Q{x+w-4} {y+4} {x+w-4} {y+26} L{x+w-4} {y+h*0.3} Z" fill="{col}"/>'
    for dx in (-w * 0.25, w * 0.25):
        g += f'<rect x="{cx+dx-9}" y="{y-24}" width="18" height="52" rx="9" fill="{BLK}"/>'
    g += txt(cx, y + h * 0.3 - w * 0.07, month, w * 0.2, WHT)
    return g + txt(cx, y + h * 0.3 + w * 0.56, str(day), w * 0.56, BLK)


def phone(cx, cy, t, w=210):
    h = w * 1.75
    x, y = cx - w / 2, cy - h / 2
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="{BLK}"/><rect x="{x+14}" y="{y+34}" width="{w-28}" height="{h-76}" rx="10" fill="{WHT}"/>'
    g += f'<circle cx="{cx}" cy="{y+h-21}" r="11" fill="{WHT}"/>'
    for k in range(3):
        ww = (w - 70) * prog(t, 0.5 + k * 0.25, 0.3)
        if ww > 2:
            g += f'<rect x="{x+34}" y="{y+70+k*44}" width="{ww:.1f}" height="18" rx="9" fill="{BLK}" opacity="0.3"/>'
    return g


def d0(t, T):
    out = head(t, "確定申告のしめきりは", 84, "令和9年3月15日", 110)
    tc = 0.3 * T
    p = clamp((t - 0.3) / (tc - 0.3)) if tc > 0.3 else 1
    day = max(1, int(round(1 + 14 * p)))
    wob = 4 * math.sin(t * 30) * (1 - p)
    out += grp(330, 770, pop(t, 0.1), cal(330, 770, "3月", day, 340), rot=wob)
    ring = f'<ellipse cx="330" cy="838" rx="150" ry="118" fill="none" stroke="{PNK}" stroke-width="16"/>'
    out += grp(330, 838, pop(t, tc + 0.1, 0.3) * (1 + 0.03 * math.sin(t * 8)), ring)
    out += grp(760, 680, pop(t, tc + 0.3), pill(760, 680, "申告の期限", 54, 380, PNK))
    out += grp(760, 830, pop(t, tc + 0.5), txt(760, 850, "令和8年分", 76))
    out += grp(760, 930, pop(t, tc + 0.5), txt(760, 950, "の所得税", 60))
    return out


def d1(t, T):
    out = head(t, "受付のスタートは", 88, "2月16日から", 124)
    x0, x1, y = 150, 930, 730
    out += f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="70" rx="35" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    p = prog(t, 0.5, 0.42 * T)
    out += f'<rect x="{x0+6}" y="{y+6}" width="{max(58,(x1-x0-12)*p):.1f}" height="58" rx="29" fill="{PNK}"/>'
    out += grp(x0 + 110, 630, pop(t, 0.2), cal(x0 + 110, 610, "2月", 16, 150, BLU))
    out += grp(x1 - 110, 630, pop(t, 0.5 + 0.42 * T, 0.3), cal(x1 - 110, 610, "3月", 15, 150))
    out += f'<circle cx="{x0+35+(x1-x0-70)*p:.1f}" cy="{y+35}" r="44" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>'
    out += grp(540, 900, pop(t, 0.6 * T), pill(540, 900, "およそ1か月", 64, 520))
    return out


def d2(t, T):
    out = head(t, "お金がもどる申告は", 88, "もっと早く出せる", 108)
    out += monster(250, 730, RED, t, 0.75 * pop(t, 0.15), chomp=False)
    out += grp(800, 720, pop(t, 0.3), icon("wallet", 720, 640) if True else "")
    for k in range(3):
        t0 = 0.3 * T + k * 0.35
        p = prog(t, t0, 0.7)
        if 0 < p:
            x = 390 + 370 * p
            yy = 700 - 150 * math.sin(math.pi * p)
            out += grp(x, yy, 1.0, coin(x, yy, 40), op=1 if p < 0.97 else 0.0)
    out += grp(540, 930, pop(t, 0.55 * T), pill(540, 930, "2月15日より前でもOK", 54, 640, PNK))
    return out


def d3(t, T):
    out = head(t, "会社員の多くは", 88, "申告がいらない", 120)
    doc = card(150, 580, 420, 380)
    doc += txt(360, 670, "年末調整", 72)
    for k in range(3):
        w = 300 * prog(t, 0.4 + k * 0.2, 0.3)
        if w > 2:
            doc += f'<rect x="210" y="{720+k*62}" width="{w:.1f}" height="24" rx="12" fill="{BLK}" opacity="0.25"/>'
    out += grp(360, 770, pop(t, 0.15), doc)
    ts = 0.45 * T
    st = f'<circle cx="430" cy="830" r="120" fill="none" stroke="{PNK}" stroke-width="16"/>' + txt(430, 858, "完了", 88, PNK)
    out += grp(430, 830, pop(t, ts, 0.3) * (1 + 0.8 * (1 - prog(t, ts, 0.3))), st, rot=-14)
    out += grp(780, 680, pop(t, ts + 0.4), pill(780, 680, "税額が確定", 50, 360))
    out += grp(780, 820, pop(t, ts + 0.65), pill(780, 820, "納税も完了", 50, 360))
    return out


def d4(t, T):
    out = head(t, "期限におくれると", 88, "追加の税がかかることも", 80)
    c = cal(280, 720, "3月", 15, 240)
    out += grp(280, 720, pop(t, 0.15), c)
    tx = 0.25 * T
    x = f'<line x1="170" y1="610" x2="390" y2="850" stroke="{RED}" stroke-width="26" stroke-linecap="round"/><line x1="390" y1="610" x2="170" y2="850" stroke="{RED}" stroke-width="26" stroke-linecap="round"/>'
    out += grp(280, 730, pop(t, tx, 0.3), x)
    out += grp(280, 930, pop(t, tx + 0.2), pill(280, 930, "期限のあと", 46, 300))
    for k, lab in enumerate(("無申告加算税", "延滞税")):
        t0 = 0.5 * T + k * 0.7
        out += grp(720, 650 + k * 150, pop(t, t0) * (1 + 0.03 * math.sin(t * 9 + k)), pill(720, 650 + k * 150, lab, 58, 460, RED))
    out += grp(720, 925, pop(t, 0.5 * T + 1.2), txt(720, 945, "がかかる場合も", 56))
    return out


def d5(t, T):
    out = head(t, "申告は", 88, "スマホからでも", 124)
    out += grp(300, 700, pop(t, 0.2), phone(300, 700, t, 180), rot=-6 + 3 * math.sin(t * 4))
    ok = f'<circle cx="300" cy="750" r="46" fill="{GRN}" stroke="{BLK}" stroke-width="6"/><path d="M278 750 L296 770 L326 732" fill="none" stroke="{WHT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    out += grp(300, 750, pop(t, 1.3), ok)
    out += grp(720, 640, pop(t, 0.4), pill(720, 640, "e-Tax", 70, 360, PNK))
    out += grp(720, 770, pop(t, 0.6), txt(720, 790, "期限は3月15日", 62))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["令和8年分の確定申告、しめきりは、令和9年3月15日です。"], cap="令和8年分は3月15日まで", csize=60, note="※所得税の申告期限・納期限", draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.3+0.1", "ding"), ("f0.3+0.3", "pop")]),
    dict(narr=["窓口での受付は、2月16日から。", "期間は、およそ1か月です。"], cap="受付は2月16日から", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.5, "swish"), ("f0.42+0.5", "pop"), ("f0.6", "ding")]),
    dict(narr=["税金がもどる還付申告は、2月15日より前でも出せます。"], cap="還付申告は早めに出せる", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "tick"), ("f0.3+0.35", "tick"), ("f0.3+0.7", "tick"), ("f0.55", "ding")]),
    dict(narr=["会社員の多くは、年末調整で終わるので、申告は不要です。"], cap="会社員の多くは申告不要", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "pop"), ("f0.45+0.4", "tick"), ("f0.45+0.65", "ding")]),
    dict(narr=["期限におくれると、無申告加算税や、延滞税がかかる場合があります。"], cap="おくれると追加の税も", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.25", "drop"), ("f0.5", "pop"), ("f0.5+0.7", "pop")]),
    dict(narr=["イータックスなら、スマホからも出せます。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), (1.3, "tick"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v093_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v093_shinkokukigen.mp4")
