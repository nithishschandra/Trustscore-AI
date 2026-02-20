from sklearn.ensemble import IsolationForest
import numpy as np

model = IsolationForest(contamination=0.1, random_state=42)

def detect_anomaly(features):
    """Detect anomalies in trust scores"""
    if isinstance(features, (int, float)):
        features = [features]
    
    X = np.array(features).reshape(-1, 1)
    prediction = model.fit_predict(X)
    return prediction[-1] == -1

def train_anomaly_detector(historical_data):
    """Train anomaly detector on historical data"""
    X = np.array(historical_data).reshape(-1, 1)
    model.fit(X)
    return model
