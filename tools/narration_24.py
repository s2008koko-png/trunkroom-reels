import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "急な転勤。荷物、どうしますか。"),
    (3.9, 3.1, "全部は持っていけない。でも、捨てたくない。"),
    (7.5, 3.1, "戻る日まで、預けておくという方法。"),
    (11.1, 3.6, "冷暖房と除湿機を完備。防犯カメラとセコムも導入。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
