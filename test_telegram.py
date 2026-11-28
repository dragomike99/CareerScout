import os

import requests

from env_loader import load_env

load_env()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")
if not TOKEN:
    raise SystemExit("Falta TELEGRAM_BOT_TOKEN en el archivo .env")

def test():
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": "🚀 ¡Hola Ingeniero! El bot de Career Scout está online."}
    r = requests.post(url, json=payload)
    print(r.json()) # Si sale 'ok: True', revisa tu Telegram

test()