"""#058 国民年金保険料を払えないとき — 免除制度と追納。
令和8年度（令和8年4月〜令和9年3月分）の国民年金保険料は月17,920円。
免除は全額・4分の3・半額・4分の1の4種類（本人・配偶者・世帯主の前年所得が一定額以下の場合に申請）。
令和8年度の納める額：4分の3免除4,480円／半額免除8,960円／4分の1免除13,440円。
全額免除の期間は、全額納付した場合の年金額の2分の1（平成21年4月分以降）。未納は受給資格期間にも年金額にも入らない。
未納のままにしておくと、将来の老齢基礎年金だけでなく、障害基礎年金や遺族基礎年金も受け取れない場合がある。
免除・納付猶予の期間は10年以内なら追納でき、老齢基礎年金を満額に近づけられる（翌年度から起算して3年度目以降は加算額）。
申請先：住所地の市（区）役所・町村役場の国民年金担当窓口、または年金事務所（電子申請もあり）。
Sources (fetched 2026-11-30): 日本年金機構 国民年金保険料の免除制度・納付猶予制度（更新日2026年11月5日）
https://www.nenkin.go.jp/service/kokunen/menjo/20150428.html /
国民年金保険料の追納制度 https://www.nenkin.go.jp/service/kokunen/menjo/20150331.html /
国民年金の加入と保険料のご案内 https://www.nenkin.go.jp/service/kokunen/kanyu/hatachi-tetsuduki.files/2026kanyuutohokenryou.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SK = f'stroke="{BLK}" stroke-width="8" stroke-linejoin="round"'


def doc(cx, cy, s=1.0, col=WHT, mark=True):
    """Original paper sheet with lines (and a green check)."""
    b = f'<rect x="{cx-70}" y="{cy-90}" width="140" height="180" rx="10" fill="{col}" {SK}/>'
    for k in range(3):
        b += f'<line x1="{cx-45}" y1="{cy-50+k*34}" x2="{cx+45}" y2="{cy-50+k*34}" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>'
    if mark:
        b += (f'<circle cx="{cx+40}" cy="{cy+55}" r="30" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
              f'<polyline points="{cx+26},{cy+55} {cx+37},{cy+67} {cx+56},{cy+44}" fill="none" stroke="{WHT}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
    return grp(cx, cy, s, b)


def d0(t, T):
    out = head(t, "国民年金 月17,920円", 84, "払えないときは？", 104)
    bill = (txt(350, 640, "国民年金保険料", 44, BLK) + f'<line x1="140" y1="662" x2="560" y2="662" stroke="{BLK}" stroke-width="5"/>'
            + txt(350, 780, "17,920円", 96, PNK) + txt(350, 850, "毎月", 44, BLK))
    out += card(110, 570, 480, 320, bill)
    t0 = 0.45 * T
    sh = 9 * math.sin(t * 38) * (1 - clamp((t - t0) / 0.8)) if t > t0 else 0
    out += grp(800 + sh, 720, 1.7, icon("wallet", 735 + sh, 640))
    y = 700 + 250 * prog(t, t0, 0.8)
    if t > t0:
        out += grp(800, y, 1, coin(800, y, 34), op=1 - clamp((t - t0 - 0.5) / 0.4))
    out += grp(790, 940, pop(t, t0 + 0.6), pill(790, 940, "お金がない…", 46, 330, PNK))
    return out


def d1(t, T):
    out = head(t, "ほうっておくと", 100, "未納あつかい", 120)
    for k, lab in enumerate(("老後", "障害", "遺族")):
        x = 105 + k * 300
        inner = txt(x + 135, 690, lab, 84, BLK) + txt(x + 135, 780, "の年金", 50, BLK)
        out += grp(x + 135, 705, pop(t, 0.15 + k * 0.2), card(x, 570, 270, 280, inner))
        t0 = 0.45 * T + k * 0.35
        p = prog(t, t0, 0.3)
        if p > 0:
            a, b = x + 35, x + 235
            out += (f'<line x1="{a}" y1="600" x2="{a+200*p:.1f}" y2="{600+220*p:.1f}" stroke="{PNK}" stroke-width="16" stroke-linecap="round" opacity="0.85"/>'
                    f'<line x1="{b}" y1="600" x2="{b-200*p:.1f}" y2="{600+220*p:.1f}" stroke="{PNK}" stroke-width="16" stroke-linecap="round" opacity="0.85"/>')
    out += grp(540, 935, pop(t, 0.45 * T + 1.2), pill(540, 935, "受け取れない場合あり", 52, 640, PNK))
    return out


def d2(t, T):
    out = head(t, "申請すれば", 100, "免除が受けられる", 104)
    rows = [("全額免除", 0, "0円"), ("4分の3免除", 4480, "4,480円"), ("半額免除", 8960, "8,960円"), ("4分の1免除", 13440, "13,440円")]
    for k, (lab, v, val) in enumerate(rows):
        y, t0 = 548 + k * 114, 0.1 * T + k * 0.3
        out += grp(250, y + 40, pop(t, t0, 0.3), txt(110, y + 58, lab, 46, BLK, "start"))
        w0, w1 = 300, 300 * v / 17920
        p = prog(t, 0.45 * T + k * 0.2, 0.6)
        w = w0 + (w1 - w0) * p
        if prog(t, t0, 0.1) > 0:
            out += f'<rect x="400" y="{y+8}" width="300" height="62" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="5" opacity="0.6"/>'
            out += hbar(400, y + 8, w if w > 6 else 0, PNK if k == 0 else GLD)
        out += grp(820, y + 40, pop(t, 0.45 * T + k * 0.2 + 0.5, 0.3), txt(725, y + 60, val, 52, PNK if k == 0 else BLK, "start"))
    return out


def d3(t, T):
    out = head(t, "全額免除でも", 100, "年金は半分つく", 110)
    base, hmax = 900, 250
    out += f'<line x1="120" y1="{base+4}" x2="960" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    cols = [("払った", 1.0, "1", BLK), ("全額免除", 0.5, "2分の1", GRN), ("未納", 0.0, "ゼロ", PNK)]
    for k, (lab, v, val, col) in enumerate(cols):
        x, t0 = 160 + k * 270, (0.15 + k * 0.22) * T
        h = hmax * v * prog(t, t0, 0.6)
        out += f'<rect x="{x}" y="{base-hmax}" width="220" height="{hmax}" rx="8" fill="none" stroke="{BLK}" stroke-width="4" stroke-dasharray="14 10" opacity="0.5"/>'
        if h > 2:
            out += f'<rect x="{x}" y="{base-h:.1f}" width="220" height="{h:.1f}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="6"/>'
        out += grp(x + 110, base + 60, pop(t, t0, 0.3), txt(x + 110, base + 76, lab, 50, BLK))
        out += grp(x + 110, base - hmax * v - 40, pop(t, t0 + 0.5, 0.3), txt(x + 110, base - hmax * v - 30, val, 64, col))
    return out


def d4(t, T):
    out = head(t, "あとから払える", 100, "10年以内なら追納", 100)
    y = 790
    out += f'<line x1="140" y1="{y}" x2="940" y2="{y}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    for k in range(11):
        x = 140 + k * 80
        s = pop(t, 0.1 + (10 - k) * 0.06, 0.2)
        out += grp(x, y, s, f'<line x1="{x}" y1="{y-26}" x2="{x}" y2="{y+26}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>')
    out += grp(940, 870, pop(t, 0.15), txt(940, 890, "今", 56, BLK))
    out += grp(160, 850, pop(t, 0.8), txt(170, 890, "10年前", 50, BLK))
    p = prog(t, 0.4 * T, 1.3)
    cx = 940 - 620 * p
    out += coin(cx, y - 72 - 18 * math.sin(math.pi * p), 48)
    out += grp(540, 600, pop(t, 0.3 * T), pill(540, 600, "免除の分をあとで払う", 46, 560))
    out += grp(540, 950, pop(t, 0.4 * T + 1.3), pill(540, 955, "年金が満額に近づく", 46, 540, PNK))
    return out


def d5(t, T):
    out = head(t, "払えないときは", 100, "放置せず申請", 120)
    for k, cx in enumerate((250, 540, 830)):
        cy = 690 - 28 * abs(math.sin(t * 6 + k * 0.9))
        out += doc(cx, cy, 0.9 * pop(t, 0.2 + k * 0.15), (WHT, "#FFF3A0", WHT)[k])
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["国民年金は、月17,920円。", "払えないときは？"], cap="払えないときどうする？", note="※令和8年度の国民年金保険料（月額）", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.45", "drop"), ("f0.45+0.6", "pop")]),
    dict(narr=["ほうっておくと、未納。", "障害や遺族の年金も、受け取れない場合があります。"], cap="ほうっておくと未納", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "tick"), ("f0.45+0.35", "tick"), ("f0.45+0.7", "tick"), ("f0.45+1.2", "pop")]),
    dict(narr=["所得が少ないときは、申請すれば免除。", "免除は4種類。"], cap="免除は4種類", note="※前年所得が一定額以下の場合・令和8年度の額", draw=d2,
         sfx=[(0.0, "whoosh")] + [(f"f0.1+{k*0.3:.2f}", "tick") for k in range(4)] + [("f0.45", "swish")]),
    dict(narr=["全額免除なら、年金額に、にぶんのいちが入ります。", "未納は、ゼロ。"], cap="免除と未納は大ちがい", note="※老齢基礎年金の額への反映", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.15", "tick"), ("f0.37", "tick"), ("f0.59", "drop"), ("f0.37+0.5", "ding")]),
    dict(narr=["免除の分は、10年以内なら、あとから払えます。"], cap="10年以内なら追納", note="※3年度目以降の追納は加算額あり", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.3", "pop"), ("f0.4", "swish"), ("f0.4+1.3", "ding")]),
    dict(narr=["払えないときは、放置せず申請。", "フォローして学ぼう。"], cap="フォローして学ぼう", note="※申請は市区町村の役所・年金事務所へ", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v058_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v058_menjo.mp4")
