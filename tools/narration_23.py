import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "仕事の書類、家にたまっていませんか。"),
    (3.9, 3.1, "捨てられない書類や資料。部屋の場所をとっていきます。"),
    (7.5, 3.3, "使わない間は、預けるという選択。"),
    (11.3, 3.3, "冷暖房と除湿機を完備。防犯カメラとセコムも導入。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
