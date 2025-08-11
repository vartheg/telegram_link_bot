from flask import Flask, redirect, request
import urllib.parse

app = Flask(__name__)

# ID и токен твоего бота
BOT_USERNAME = "Milliondollaroveqw_bot"  # без @
BOT_TOKEN = "8398391362:AAFKLmkfCm4ad_-anEEAv-Ct4lFf0X7cyNU"

# URL, куда будем направлять человека для авторизации и подключения бота
@app.route("/connect")
def connect():
    # Генерация deep-link для подключения бота и передачи данных
    start_param = "auto_connect_business"
    tg_url = f"https://t.me/{BOT_USERNAME}?start={urllib.parse.quote(start_param)}"
    return redirect(tg_url)

# Обработка входящих апдейтов от Telegram
@app.route(f"/{BOT_TOKEN}", methods=["POST"])
def webhook():
    data = request.json
    # Здесь логика — если start_param == auto_connect_business, подключаем бизнес-аккаунт
    print(data)
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)