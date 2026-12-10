import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "来客用の布団、押し入れを占領していませんか？"),
    (3.9, 2.7, "でも、使うのは年に数回だけ。"),
    (7.1, 3.3, "使わない間は預けて、押し入れすっきり。"),
    (10.9, 3.8, "冷暖房と除湿機完備の屋内型。池ノ上駅から徒歩三十秒。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
