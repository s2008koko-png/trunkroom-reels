import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.9, "捨てる？残す？迷うモノ、ありませんか。"),
    (3.7, 3.1, "二択じゃなくて大丈夫。三つ目は、預ける。"),
    (7.3, 3.1, "迷ったら、いったん預けて、ゆっくり決める。"),
    (10.9, 3.6, "冷暖房と除湿機を完備。防犯カメラとセコムも導入。"),
    (14.9, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.4, bgm="bgm.wav", out="audio.wav")
