import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.9, "リフォーム中、家具はどこに置きますか？"),
    (3.7, 3.1, "工事する部屋を空けたいのに、家具の置き場がない。"),
    (7.3, 3.1, "工事が終わるまで、いったん預けましょう。"),
    (10.9, 3.5, "冷暖房と除湿機完備の屋内型。防犯も安心です。"),
    (14.9, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.4, bgm="bgm.wav", out="audio.wav")
