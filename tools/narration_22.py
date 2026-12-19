import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "トランクルーム選び。借りる前に、まず見てみませんか。"),
    (3.9, 3.3, "その一、駅からの近さ。池ノ上駅から徒歩三十秒。"),
    (7.7, 3.1, "その二、室内の空気。冷暖房と除湿機を完備。"),
    (11.3, 3.1, "その三、防犯。防犯カメラ、セコム、アイシーカードキー。"),
    (14.9, 3.5, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
