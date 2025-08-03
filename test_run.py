import requests
from utils.config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

def send_test_message():
    message = "🚀 Bot setup complete! Real-time trading alerts are working 🔥"

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message
    }

    response = requests.post(url, data=payload)
    print("Status:", response.status_code)
    print("Response:", response.json())

if __name__ == "__main__":
    send_test_message()
