import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "集めたレコードやシーディー。置き場所に、困っていませんか？"),
    (3.9, 3.1, "コレクションは増える一方。棚はもういっぱい。"),
    (7.5, 2.9, "好きで集めたモノだから、手放さずに預ける。"),
    (10.9, 3.5, "冷暖房と除湿機完備の屋内型。駅から徒歩三十秒。"),
    (14.9, 3.5, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
