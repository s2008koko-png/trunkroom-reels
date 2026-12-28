import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.0, "扇風機、冬はどこに置いていますか？"),
    (3.7, 3.4, "季節家電の出番は、その季節だけ。あとは場所をとります。"),
    (7.5, 3.4, "使わない間は預けて、使う季節だけ家に。"),
    (11.3, 3.5, "冷暖房と除湿機完備の屋内型。いつでも出し入れ自由。"),
    (15.2, 3.2, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
