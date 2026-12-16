import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "ベビー用品。使う時期は、あっという間。"),
    (3.9, 3.1, "ベビーカーや小さくなった服。でも捨てられない。"),
    (7.5, 3.1, "次に使う日まで、預けるという選択。"),
    (11.1, 3.3, "冷暖房と除湿機完備。駅から徒歩三十秒。"),
    (14.9, 3.5, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
