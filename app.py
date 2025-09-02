from flask import Flask, request
import requests

app = Flask(__name__)

TELEGRAM_TOKEN = 7957925574:AAHKOl2FKo7c5rDJD_VUSBHNpTNdyElGB9Q   # вставь свой токен
CHAT_ID = 8000550502         # вставь свой chat_id

@app.route("/tradingview", methods=["POST"])
def tradingview():
    data = request.json
    text = f"Сигнал: {data.get('signal')} | {data.get('symbol')} | Цена: {data.get('price')}"
    send_telegram_message(text)
    return "ok"

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    requests.post(url, json=payload)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
