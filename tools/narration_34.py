import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.0, "今年も、あと少し。来年の目標は？"),
    (3.7, 3.4, "毎年の目標、片付け。でも捨てるのは大変。"),
    (7.5, 3.2, "捨てなくて大丈夫。使わないモノは預けましょう。"),
    (11.1, 3.4, "冷暖房と除湿機完備。防犯カメラとセコムで安心。"),
    (14.9, 3.4, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.4, bgm="bgm.wav", out="audio.wav")
