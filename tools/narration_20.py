import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "引っ越しの荷物。新居に、入りきらない？"),
    (3.9, 3.1, "収納が少ない。段ボールが片付かない。"),
    (7.5, 3.1, "入りきらない荷物は、いったん預ける。"),
    (11.1, 3.3, "駅から徒歩三十秒。二十四時間、出し入れ自由。"),
    (14.9, 3.5, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
