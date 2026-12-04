import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "預けた荷物、ちゃんと守られてる？"),
    (3.9, 3.3, "防犯カメラが、二十四時間監視。"),
    (7.7, 3.5, "セコム導入。アイシーカードキーで入室します。"),
    (11.6, 3.4, "冷暖房、除湿機完備。池ノ上駅から徒歩三十秒。"),
    (15.5, 3.5, "ディーエストランクルーム代沢。ウェブで内覧予約できます。"),
], total=19.2, bgm="bgm.wav", out="audio.wav")
