"""#064 ねんきん定期便 — 毎年誕生月に届く年金の記録（50歳以上は見込額・35/45/59歳は封書）.
Sources (fetched 2026-12-02):
  日本年金機構 大切なお知らせ、「ねんきん定期便」をお届けしています（更新日 2026年4月1日）
    https://www.nenkin.go.jp/service/nenkinkiroku/torikumi/teikibin/20150331-05.html
  日本年金機構 「ねんきん定期便」は、どのような人に送っているのですか。
    https://www.nenkin.go.jp/section/faq/nteikibin/teikibin/gaiyou/20140602-01.html
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

NOTE = "※日本年金機構 ねんきん定期便"


def postcard(x, y, w=200, h=130):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
            f'<rect x="{x+w-46:.1f}" y="{y+14:.1f}" width="30" height="36" fill="{PNK}" stroke="{BLK}" stroke-width="4"/>'
            f'<line x1="{x+20:.1f}" y1="{y+70:.1f}" x2="{x+w-60:.1f}" y2="{y+70:.1f}" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
            f'<line x1="{x+20:.1f}" y1="{y+98:.1f}" x2="{x+w-90:.1f}" y2="{y+98:.1f}" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>')


def d0(t, T):
    out = head(t, "50歳をすぎると", 84, "年金の見込額が届く", 96)
    out += (f'<rect x="780" y="830" width="40" height="150" fill="{BLK}"/><line x1="700" y1="982" x2="900" y2="982" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="680" y="620" width="240" height="220" rx="34" fill="{RED}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="715" y="680" width="170" height="24" rx="8" fill="{BLK}"/>' + txt(800, 790, "〒", 70, WHT))
    p = prog(t, 0.35 * T, 0.9)
    x = 130 + 590 * p
    out += grp(x + 100, 695, 1 - 0.75 * p, postcard(x, 630 + 4 * math.sin(t * 8)), rot=-6 * (1 - p), op=1 - clamp((p - 0.85) / 0.15))
    out += grp(370, 900, pop(t, 0.35 * T + 0.9), pill(370, 900, "毎年 誕生月に届く", 46, 480, PNK))
    return out


def d1(t, T):
    out = head(t, "書いてあるのは", 80, "あなたの年金記録", 104)
    out += grp(540, 765, pop(t, 0.15), card(140, 545, 800, 440, txt(190, 620, "ねんきん定期便", 44, PNK2, "start")
               + f'<rect x="850" y="570" width="50" height="60" fill="{PNK}" stroke="{BLK}" stroke-width="5"/>'))
    rows = [(BLU, "払った保険料の額"), (GRN, "年金に加入した期間"), (GLD, "直近13か月の記録")]
    for k, (col, lab) in enumerate(rows):
        y, t0 = 715 + k * 100, 0.15 * T + k * 0.25 * T
        out += grp(210, y, pop(t, t0, 0.3), f'<rect x="180" y="{y-30}" width="60" height="60" rx="12" fill="{col}" stroke="{BLK}" stroke-width="6"/>')
        out += grp(500, y, pop(t, t0 + 0.12, 0.3), txt(270, y + 19, lab, 52, BLK, "start"))
    return out


def d2(t, T):
    out = head(t, "50歳で", 84, "中身が変わる", 120)
    out += f'<line x1="130" y1="984" x2="950" y2="984" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    cols = [(300, "50歳未満", BLU, 150, "これまでの実績分", 0.08 * T), (780, "50歳以上", PNK, 290, "受け取る見込額", 0.5 * T)]
    for cx, age, col, hh, lab, t0 in cols:
        h = hh * prog(t, t0 + 0.2, 0.7)
        out += grp(cx, 575, pop(t, t0), pill(cx, 575, age, 46, 280))
        if h > 0:
            out += f'<rect x="{cx-110}" y="{980-h:.1f}" width="220" height="{h:.1f}" rx="10" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
        out += grp(cx, 955 - hh, pop(t, t0 + 0.7, 0.3), txt(cx, 962 - hh, lab, 42, BLK))
    return out


def d3(t, T):
    out = head(t, "35・45・59歳は", 84, "封書で届く", 124)
    for k, age in enumerate(("35歳", "45歳", "59歳")):
        out += grp(200, 620 + k * 130, pop(t, 0.1 * T + k * 0.14 * T), pill(200, 620 + k * 130, age, 54, 210, PNK))
    p = prog(t, 0.55 * T, 0.8)
    env = (f'<rect x="490" y="{720-135*p:.1f}" width="300" height="220" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>' + txt(640, 792 - 135 * p, "全期間", 54, PNK)
           + f'<line x1="530" y1="{820-135*p:.1f}" x2="750" y2="{820-135*p:.1f}" stroke="{BLK}" stroke-width="6" stroke-linecap="round" opacity="0.5"/>'
           + f'<rect x="450" y="720" width="380" height="250" rx="14" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
           + f'<path d="M450 726 L640 850 L830 726" fill="none" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    return out + grp(640, 800, pop(t, 0.42 * T), env)


def d4(t, T):
    out = head(t, "ただし 50歳未満は", 80, "今までの分だけ", 112)
    w = 380 * prog(t, 0.3, 0.8)
    out += hbar(120, 640, w, BLU, 120) + grp(310, 600, pop(t, 0.8), txt(310, 615, "今までの分", 46, BLU))
    blink = 0.45 + 0.4 * abs(math.sin(t * 4))
    out += grp(730, 700, pop(t, 0.45 * T), f'<rect x="506" y="640" width="454" height="120" rx="8" fill="{WHT}" fill-opacity="0.5" stroke="{BLK}" stroke-width="6" stroke-dasharray="22 16" opacity="{blink:.2f}"/>'
               + txt(733, 615, "これからの分", 46, BLK) + txt(733, 728, "？", 80, BLK))
    return out + grp(540, 900, pop(t, 0.62 * T), pill(540, 900, "これからの分は まだ入っていない", 40, 720, PNK))


def d5(t, T):
    out = head(t, "スマホなら", 80, "いつでも見られる", 104)
    ph = (f'<rect x="440" y="540" width="200" height="315" rx="30" fill="{BLK}"/><rect x="456" y="572" width="168" height="250" rx="10" fill="{WHT}"/>')
    for k, v in enumerate((60, 100, 140, 190)):
        h = v * prog(t, 0.5 + k * 0.2, 0.4)
        ph += f'<rect x="{474+k*36}" y="{806-h:.1f}" width="26" height="{h:.1f}" fill="{PNK if k == 3 else BLU}"/>'
    out += grp(540, 700, pop(t, 0.2), ph, rot=3 * math.sin(t * 3))
    out += grp(220, 700, pop(t, 0.4), postcard(120, 640 - 10 * abs(math.sin(t * 5)))) + grp(860, 700, pop(t, 0.55), pill(860, 700, "24時間", 48, 240, PNK))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["毎年、たんじょうづきに届く、ねんきん定期便。"], cap="ねんきん定期便とは", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.35", "swish"), ("f0.35+0.9", "ding")]),
    dict(narr=["書いてあるのは、払った保険料と、加入した期間。"], cap="保険料と加入期間", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.15", "pop"), ("f0.4", "pop"), ("f0.65", "pop")]),
    dict(narr=["50歳未満は、これまでの実績に応じた年金額。", "50歳以上は、受け取る見込額がのります。"], cap="50歳以上は見込額", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.08", "pop"), ("f0.5", "pop"), ("f0.5+0.7", "ding")]),
    dict(narr=["35歳、45歳、59歳は、封書で全期間の記録が届きます。"], cap="全期間の記録を確認", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.24", "pop"), ("f0.38", "pop"), ("f0.55", "swish")]),
    dict(narr=["ただし、50歳未満の金額は、今までの分だけ。", "これからの分は、入っていません。"], cap="少なく見えるのは当然", draw=d4,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.45", "pop"), ("f0.62", "pop")]),
    dict(narr=["ねんきんネットなら、スマホでいつでも見られます。", "フォローして、お金を学ぼう。"], cap="ねんきんネットで確認", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v064_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v064_teikibin.mp4")
