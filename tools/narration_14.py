import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.0, "年末年始、実家の片付け、進んでいますか？"),
    (3.7, 3.1, "捨てるか迷う、思い出の品。"),
    (7.3, 3.2, "迷ったら、いったん預ける。ゆっくり決めれば大丈夫。"),
    (10.9, 3.9, "冷暖房と除湿機完備の屋内型。セコム導入で安心。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
