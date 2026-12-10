"""#088 解雇予告と解雇予告手当 — 会社が労働者を解雇するときは少なくとも30日前に予告が必要。予告しない場合は30日分以上の平均賃金（解雇予告手当）。
予告の日数が30日に満たない場合は不足日数分の平均賃金（例：解雇日の10日前に予告→20日×平均賃金）。
そもそも客観的に合理的な理由を欠き社会通念上相当と認められない解雇はできない（労働契約法第16条）。
例外：天災事変その他やむを得ない事由で事業の継続が不可能／労働者の責に帰すべき事由 → 予告・手当は不要（労働基準監督署長の認定が必要・労基法20条3項）。
Sources (fetched 2026-12-10):
厚生労働省 労働契約の終了に関するルール
  https://www.mhlw.go.jp/seisakunitsuite/bunya/koyou_roudou/roudouseisaku/chushoukigyou/keiyakushuryo_rule.html
厚生労働省 確かめよう労働条件 Q&A 解雇予告期間が足りない場合
  https://www.check-roudou.mhlw.go.jp/qa/roudousya/kaiko/q3.html
厚生労働省 確かめよう労働条件 Q&A 解雇予告や予告手当の不要な場合
  https://www.check-roudou.mhlw.go.jp/qa/roudousya/kaiko/q2.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def cell(x, y, w, h, on, col=GLD, mark="¥"):
    c = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{col if on else WHT}" stroke="{BLK}" stroke-width="6"/>'
    if on and mark:
        c += txt(x + w / 2, y + h / 2 + 17, mark, 46)
    return c


def flag(x, label, col, s):
    g = (f'<line x1="{x}" y1="640" x2="{x}" y2="830" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
         f'<polygon points="{x},640 {x+130},675 {x},712" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>') + txt(x + 20, 615, label, 52)
    return grp(x, 735, s, g)


def d0(t, T):
    out = head(t, "「明日から来るな」は", 84, "30日分の手当が必要", 96)
    tf = 0.4 * T
    n_on = int(30 * clamp((t - tf) / 1.5) + 0.001)
    for k in range(30):
        x, y = 114 + (k % 10) * 86, 555 + (k // 10) * 108
        out += grp(x + 39, y + 48, pop(t, 0.1 + k * 0.012, 0.2), cell(x, y, 78, 96, k < n_on))
    out += grp(540, 950, pop(t, tf + 1.5), txt(540, 978, "30日分以上の平均賃金", 62, PNK))
    return out


def d1(t, T):
    out = head(t, "解雇するなら", 88, "30日前に予告", 116)
    out += f'<line x1="130" y1="830" x2="950" y2="830" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += flag(200, "予告", BLU, pop(t, 0.15))
    p = prog(t, 0.3 * T, 1.2)
    x2 = 215 + 590 * p
    if p > 0.01:
        out += (f'<line x1="215" y1="775" x2="{x2:.1f}" y2="775" stroke="{PNK}" stroke-width="18" stroke-linecap="round"/>'
                f'<polygon points="{x2:.1f},745 {x2+44:.1f},775 {x2:.1f},805" fill="{PNK}"/>')
    out += flag(850, "解雇日", RED, pop(t, 0.3 * T + 1.2))
    out += grp(520, 690, pop(t, 0.3 * T, 0.3), txt(520, 720, f"{int(round(30 * p))}日", 130, PNK if p >= 1 else BLK))
    out += grp(540, 940, pop(t, 0.7 * T), pill(540, 940, "少なくとも30日前", 52, 520))
    return out


def d2(t, T):
    out = head(t, "予告が10日前なら", 84, "20日分を払う", 116)
    n_blue = int(10 * clamp((t - 0.1 * T) / 0.6) + 0.001)
    n_gold = int(20 * clamp((t - 0.45 * T) / 1.0) + 0.001)
    for k in range(30):
        x, y = 114 + (k % 10) * 86, 555 + (k // 10) * 92
        if k < 10:
            c = cell(x, y, 78, 80, k < n_blue, BLU, "")
        else:
            c = cell(x, y, 78, 80, k - 10 < n_gold, GLD, "¥")
        out += grp(x + 39, y + 40, pop(t, 0.05 + k * 0.01, 0.2), c)
    out += grp(300, 900, pop(t, 0.1 * T + 0.6), pill(300, 900, "予告 10日", 50, 330, BLU))
    out += grp(540, 900, pop(t, 0.45 * T, 0.25), txt(540, 920, "＋", 70))
    out += grp(770, 900, pop(t, 0.45 * T + 1.0), pill(770, 900, "手当 20日分", 50, 380, PNK))
    return out


def d3(t, T):
    out = head(t, "そもそも", 88, "理由のない解雇はダメ", 88)
    sheet = (f'<rect x="150" y="570" width="300" height="390" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(300, 670, "解雇", 90)
             + "".join(f'<line x1="200" y1="{730+k*48}" x2="400" y2="{730+k*48}" stroke="{BLK}" stroke-width="7" stroke-linecap="round" opacity="0.35"/>' for k in range(4)))
    out += grp(300, 765, pop(t, 0.15), sheet)
    ts = 0.5 * T
    x = (f'<line x1="190" y1="640" x2="410" y2="900" stroke="{PNK}" stroke-width="36" stroke-linecap="round"/>'
         f'<line x1="410" y1="640" x2="190" y2="900" stroke="{PNK}" stroke-width="36" stroke-linecap="round"/>')
    out += grp(300, 770, pop(t, ts, 0.3) * (1 + 0.5 * (1 - prog(t, ts, 0.3))), x)
    for k, (lab, t0) in enumerate((("合理的な理由", 0.15 * T), ("社会的に相当", 0.32 * T))):
        y = 600 + k * 180
        c = card(510, y, 440, 140, f'<circle cx="580" cy="{y+70}" r="40" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>' + txt(580, y + 90, "要", 46, WHT) + txt(640, y + 90, lab, 46, BLK, "start"))
        out += grp(730, y + 70, pop(t, t0), c)
    return out


def bolt(cx, cy):
    return f'<polygon points="{cx+10},{cy-56} {cx-34},{cy+8} {cx-4},{cy+8} {cx-14},{cy+56} {cx+34},{cy-12} {cx+4},{cy-12}" fill="{GLD}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'


def d4(t, T):
    out = head(t, "ただし", 88, "予告がいらない例外", 96)
    items = [("天災で事業が続かない", bolt, 0.12 * T), ("本人に重大な責任", None, 0.32 * T)]
    for k, (lab, ic, t0) in enumerate(items):
        y = 550 + k * 160
        inner = ic(172, y + 66) if ic else f'<circle cx="172" cy="{y+66}" r="46" fill="{RED}" stroke="{BLK}" stroke-width="6"/>' + txt(172, y + 90, "！", 62, WHT)
        c = card(100, y, 880, 132, inner + txt(250, y + 86, lab, 54, BLK, "start"))
        out += grp(540, y + 66, pop(t, t0), c, rot=1.5 * math.sin(t * 5 + k) * (1 if t > t0 else 0))
    stamp = f'<rect x="210" y="880" width="660" height="110" rx="55" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(540, 955, "労基署の認定が必要", 56, WHT)
    out += grp(540, 935, pop(t, 0.6 * T) * (1 + 0.04 * math.sin(t * 8)), stamp)
    return out


def d5(t, T):
    out = head(t, "突然のクビには", 88, "30日のルール", 116)
    for k in range(10):
        x = 114 + k * 86
        dy = -22 * abs(math.sin(t * 5 + k * 0.5))
        out += grp(x + 39, 690, pop(t, 0.15 + k * 0.05, 0.25), cell(x, 640 + dy, 78, 96, True))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["明日から来なくていい、と言われたら。", "会社は、30日分以上の手当を払う決まりです。"], cap="名前は解雇予告手当", note="※予告なしの解雇の場合・例外あり", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.4", "swish"), ("f0.4+1.5", "ding")]),
    dict(narr=["会社が人をやめさせるときは、少なくとも30日前に、予告が必要です。"], cap="解雇は30日前に予告", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "swish"), ("f0.3+1.2", "pop"), ("f0.7", "ding")]),
    dict(narr=["予告が10日前なら、足りない20日分の、平均賃金を払います。"], cap="足りない日数分を払う", note="※解雇予告手当・労働基準法第20条", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.45", "swish"), ("f0.45+1.0", "ding")]),
    dict(narr=["そもそも、合理的な理由のない解雇は、できません。"], cap="労働契約法のルール", note="※労働契約法第16条", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.15", "pop"), ("f0.32", "pop"), ("f0.5", "chomp")]),
    dict(narr=["ただし、天災で事業を続けられないときなどは、例外。", "労働基準監督署の認定が必要です。"], cap="例外は認定が必要", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.32", "pop"), ("f0.6", "ding")]),
    dict(narr=["突然のクビには、30日のルール。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), (0.6, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v088_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v088_kaikoyokoku.mp4")
