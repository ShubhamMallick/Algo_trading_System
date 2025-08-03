from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import ta
import pandas as pd

def train_model(df):
    try:
        if df.empty or len(df) < 50:  # Need minimum data for training
            print("Warning: Insufficient data for ML model training")
            return 0.0
            
        df = df.dropna().copy()
        
        # Flatten MultiIndex columns for easier handling
        df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]
        
        # Handle Close column
        if isinstance(df['Close'], pd.DataFrame):
            close_series = df['Close'].iloc[:, 0]
        else:
            close_series = df['Close']
        
        df['macd'] = ta.trend.MACD(close_series).macd()
        df['target'] = (close_series.shift(-1) > close_series).astype(int)
        
        # Handle Volume column
        if isinstance(df['Volume'], pd.DataFrame):
            volume_series = df['Volume'].iloc[:, 0]
        else:
            volume_series = df['Volume']
        
        df['volume_clean'] = volume_series
        features = ['rsi', 'macd', 'volume_clean']
        df = df.dropna(subset=features + ['target'])

        if len(df) < 20:  # Need minimum data after cleaning
            print("Warning: Insufficient data after cleaning for ML model")
            return 0.0

        # Ensure all features exist in the DataFrame
        available_features = [f for f in features if f in df.columns]
        if len(available_features) < len(features):
            missing_features = set(features) - set(available_features)
            print(f"Warning: Missing features {missing_features}. Available columns: {list(df.columns)}")
            features = available_features
        
        if len(features) == 0:
            print("No features available for ML model")
            return 0.0
            
        X = df[features]
        y = df['target']
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        model = DecisionTreeClassifier(random_state=42)
        model.fit(X_train, y_train)
        accuracy = accuracy_score(y_test, model.predict(X_test))
        
        print(f"ML model trained successfully. Accuracy: {accuracy:.2f}")
        return accuracy
        
    except Exception as e:
        print(f"Error training ML model: {e}")
        return 0.0
