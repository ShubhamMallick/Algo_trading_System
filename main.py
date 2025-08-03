import pandas as pd
from data_fetch.fetch_data import fetch_stock_data
from strategy.signal_generator import generate_signals
from ml_model.predict_movement import train_model
from google_sheets.sheet_logger import log_trade_row
from automation.telegram import send_telegram_alert

def run_pipeline():
    tickers = ["RELIANCE.NS", "TCS.NS", "INFY.NS"]
    for ticker in tickers:
        try:
            print(f"\n--- Processing {ticker} ---")
            df = fetch_stock_data(ticker)
            
            if df.empty:
                print(f"Skipping {ticker} due to empty data")
                continue
                
            df = generate_signals(df)

            if not df.empty and len(df) > 0:
                latest = df.iloc[-1]
                
                # Handle buy_signal properly - it might be a Series
                buy_signal = latest['buy_signal']
                if isinstance(buy_signal, pd.Series):
                    buy_signal = buy_signal.iloc[0] if len(buy_signal) > 0 else False
                
                if buy_signal:
                    # Handle Close price properly
                    close_price = latest['Close']
                    if isinstance(close_price, pd.Series):
                        close_price = close_price.iloc[0] if len(close_price) > 0 else 0
                    
                    log_trade_row([str(latest.name.date()), ticker, "BUY", close_price, ""])
                    send_telegram_alert(f"Buy Signal for {ticker} at {close_price}")

                accuracy = train_model(df)
                print(f"ML Accuracy for {ticker}: {accuracy:.2f}")
            else:
                print(f"No valid data for {ticker} after signal generation")
        
        except Exception as e:
            print(f"Error in {ticker} pipeline: {e}")
            send_telegram_alert(f"Error in {ticker} pipeline: {e}")

if __name__ == "__main__":
    run_pipeline()
