import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.0, "あけまして、おめでとうございます。"),
    (3.7, 3.4, "お正月に見返す、アルバムや子どもの作品。"),
    (7.5, 3.2, "増えていくけど、捨てられない。"),
    (11.1, 3.4, "思い出は預けましょう。冷暖房と除湿機完備の屋内型。"),
    (14.9, 3.4, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.4, bgm="bgm.wav", out="audio.wav")
