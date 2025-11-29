import os
import logging
import json
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

TOKEN = os.environ.get("TOKEN")
if not TOKEN:
    raise RuntimeError("TOKEN not set!")

BOT_URL = f"https://api.telegram.org/bot{TOKEN}"

@app.route('/')
def home():
    return '''
    <h1>TIẾN LÊN 2025 - BOT LIVE</h1>
    <p><a href="/setwebhook">Set Webhook</a></p>
    '''

@app.route('/setwebhook')
def set_webhook():
    url = f"https://{request.host}/webhook"
    r = requests.post(f"{BOT_URL}/setWebhook?url={url}")
    return f"Webhook set to {url}" if r.json()['ok'] else "Failed"

@app.route('/webhook', methods=['POST'])
def webhook():
    update = request.get_json()
    if 'message' in update:
        msg = update['message']
        chat_id = msg['chat']['id']
        text = msg.get('text', '')

        if text == '/start':
            requests.post(f"{BOT_URL}/sendMessage", json={
                "chat_id": chat_id,
                "text": "Chào mừng bạn đến TIẾN LÊN 2025!\nBấm nút bên dưới để chơi ngay",
                "reply_markup": {
                    "inline_keyboard": [[{
                        "text": "Chơi Tiến Lên Miền Nam",
                        "web_app": {"url": "https://tienlen-miniapp.onrender.com"}  # ← sẽ hoạt động ngay khi bạn deploy xong game
                    }]]
                }
            })
    return 'OK'

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
