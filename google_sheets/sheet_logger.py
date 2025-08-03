import gspread
from oauth2client.service_account import ServiceAccountCredentials
from utils.config import GOOGLE_SHEET_NAME, CRED_FILE

def log_trade_row(data):
    try:
        scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
        creds = ServiceAccountCredentials.from_json_keyfile_name(CRED_FILE, scope)
        client = gspread.authorize(creds)
        
        sheet = client.open(GOOGLE_SHEET_NAME).worksheet("Trade_Log")
        sheet.append_row(data)
        print(f"Trade logged successfully: {data}")
        
    except Exception as e:
        print(f"Error logging trade to Google Sheets: {e}")
        # Fallback: just print the data
        print(f"Trade data (not logged): {data}")
