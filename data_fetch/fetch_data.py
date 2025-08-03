import yfinance as yf
import pandas as pd

def fetch_stock_data(ticker, period='6mo', interval='1d'):
    try:
        df = yf.download(ticker, period=period, interval=interval)
        if df.empty:
            raise ValueError(f"No data found for ticker: {ticker}")
        
        df.dropna(inplace=True)
        print(f"Successfully fetched data for {ticker}: {len(df)} rows")
        return df
        
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        # Return empty DataFrame with expected columns
        return pd.DataFrame(columns=['Open', 'High', 'Low', 'Close', 'Volume'])
