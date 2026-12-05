import os
from gtts import gTTS

train_name = os.environ.get("TRAIN_NAME", "はくたか 560号")
train_name_en = os.environ.get("TRAIN_NAME_EN", "Hakutaka 560")
destination = os.environ.get("DESTINATION", "東京")
destination_en = os.environ.get("DESTINATION_EN", "Tokyo")
stops = os.environ.get("STOPS", "長野、軽井沢、高崎、大宮、上野")
stops_en = os.environ.get("STOPS_EN", "Nagano, Karuizawa, Takasaki, Omiya, and Ueno")
next_station = os.environ.get("NEXT_STATION", "長野")
next_station_en = os.environ.get("NEXT_STATION_EN", "Nagano")

jp_text = (
    f"今日も、北陸新幹線をご利用くださいまして、ありがとうございます。"
    f"この電車は、{train_name}、{destination}行きです。"
    f"途中の停車駅は、{stops}です。"
    f"次は、{next_station}、{next_station}です。"
    f"お出口は、左側です。"
)

en_text = (
    f"Ladies and gentlemen, welcome aboard the Hokuriku Shinkansen. "
    f"This is the {train_name_en} superexpress bound for {destination_en}. "
    f"We will be stopping at {stops_en} stations before arriving at {destination_en} terminal. "
    f"The next station is {next_station_en}."
)

os.makedirs("output", exist_ok=True)

tts_jp = gTTS(text=jp_text, lang="ja")
tts_jp.save("output/announcement_jp.mp3")

tts_en = gTTS(text=en_text, lang="en")
tts_en.save("output/announcement_en.mp3")

with open("output/script.txt", "w", encoding="utf-8") as f:
    f.write(f"【日本語】\n{jp_text}\n\n【English】\n{en_text}\n")
