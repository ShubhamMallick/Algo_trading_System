import pandas as pd
import ta

def generate_signals(df):
    try:
        if df.empty:
            print("Warning: Empty DataFrame provided to generate_signals")
            return df
            
        df = df.copy()  # Create a copy to avoid modifying original
        
        # Handle MultiIndex columns from yfinance
        if isinstance(df['Close'], pd.DataFrame):
            close_series = df['Close'].iloc[:, 0]  # Get the first column
        else:
            close_series = df['Close']
        
        df['rsi'] = ta.momentum.RSIIndicator(close_series).rsi()
        df['20dma'] = close_series.rolling(window=20).mean()
        df['50dma'] = close_series.rolling(window=50).mean()
        df['buy_signal'] = (df['rsi'] < 30) & (df['20dma'] > df['50dma'])
        
        print(f"Signals generated successfully. Buy signals: {df['buy_signal'].sum()}")
        return df
        
    except Exception as e:
        print(f"Error generating signals: {e}")
        return df
