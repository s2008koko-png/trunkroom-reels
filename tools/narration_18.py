import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "結露の季節。押し入れの湿気、気になりませんか？"),
    (3.9, 3.1, "服や本、アルバム。大切なモノは置き場所が大事。"),
    (7.5, 3.1, "ディーエストランクルーム代沢は、冷暖房と除湿機完備。"),
    (11.1, 3.3, "駅から徒歩三十秒。二十四時間、出し入れ自由。"),
    (14.9, 3.5, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
