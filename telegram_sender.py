import requests
import os


def send_to_telegram(message: str):
    bot_token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]

    # Telegram max message length is 4096 chars
    # Split into chunks if needed
    max_length = 4000
    chunks = []

    if len(message) <= max_length:
        chunks = [message]
    else:
        lines = message.split("\n")
        current_chunk = ""
        for line in lines:
            if len(current_chunk) + len(line) + 1 > max_length:
                chunks.append(current_chunk)
                current_chunk = line
            else:
                current_chunk += ("\n" + line) if current_chunk else line
        if current_chunk:
            chunks.append(current_chunk)

    for i, chunk in enumerate(chunks):
        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": chunk,
        }
        response = requests.post(url, json=payload)
        if response.ok:
            print(f"✅ Telegram message {i+1}/{len(chunks)} sent")
        else:
            print(f"❌ Telegram error: {response.status_code} — {response.text}")
            raise Exception(f"Failed to send Telegram message: {response.text}")
