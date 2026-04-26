"""
Anomaly Detection Module
=========================
Detects unusual stress/behavior spikes using Isolation Forest.
Flags students with anomalous patterns for early intervention.
"""

import numpy as np
import pandas as pd
import joblib
from pathlib import Path
from sklearn.ensemble import IsolationForest


def train_anomaly_detector(
    X: pd.DataFrame,
    contamination: float = 0.1,
    save_path: str = None,
    random_state: int = 42,
) -> IsolationForest:
    """
    Train an Isolation Forest model for anomaly detection.

    Args:
        X: Feature matrix (same features used for burnout prediction).
        contamination: Expected proportion of anomalies (default 10%).
        save_path: Optional path to save the trained model.
        random_state: Random seed.

    Returns:
        Trained IsolationForest model.
    """
    print("🔍 Training anomaly detector...")

    iso_forest = IsolationForest(
        n_estimators=200,
        contamination=contamination,
        random_state=random_state,
        n_jobs=-1,
    )
    iso_forest.fit(X)

    # Count anomalies in training data
    predictions = iso_forest.predict(X)
    n_anomalies = (predictions == -1).sum()
    print(f"  ↳ Detected {n_anomalies} anomalies in training data ({n_anomalies/len(X)*100:.1f}%)")

    if save_path:
        path = Path(save_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(iso_forest, path)
        print(f"  ↳ Anomaly detector saved to {path}")

    return iso_forest


def detect_anomaly(model: IsolationForest, input_data: pd.DataFrame) -> dict:
    """
    Check if a student's data point is anomalous.

    Args:
        model: Trained IsolationForest model.
        input_data: Single-row DataFrame with student features.

    Returns:
        Dictionary with anomaly flag, score, and interpretation.
    """
    prediction = model.predict(input_data)
    anomaly_score = model.decision_function(input_data)

    is_anomaly = bool(prediction[0] == -1)
    score = round(float(anomaly_score[0]), 4)

    # Interpret the score
    if is_anomaly:
        if score < -0.3:
            severity = "high"
            message = "⚠️ Highly unusual behavior pattern detected. Immediate attention recommended."
        else:
            severity = "moderate"
            message = "⚡ Unusual behavior pattern detected. Monitor closely."
    else:
        severity = "none"
        message = "✅ Behavior patterns are within normal range."

    return {
        "is_anomaly": is_anomaly,
        "anomaly_score": score,
        "severity": severity,
        "message": message,
    }
