import requests
import urllib.parse
from utils.config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

def send_telegram_alert(message):
    try:
        # URL encode the message to handle special characters
        encoded_message = urllib.parse.quote(message)
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage?chat_id={TELEGRAM_CHAT_ID}&text={encoded_message}"
        response = requests.get(url)
        
        if response.status_code != 200:
            print(f"Telegram API error: {response.status_code} - {response.text}")
        else:
            print(f"Telegram message sent successfully: {message}")
            
    except Exception as e:
        print(f"Error sending Telegram message: {e}")
