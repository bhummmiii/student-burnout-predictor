"""
/predict Endpoint
==================
Accepts student features, returns burnout score, risk level,
key contributing factors, and personalized suggestions.
"""

import pandas as pd
import numpy as np
from fastapi import APIRouter, HTTPException

from api.schemas import StudentFeatures, PredictionResponse
from ml.feature_engineering import add_engineered_features
from ml.nlp_module import analyze_sentiment, get_burnout_adjustment
from ml.anomaly import detect_anomaly
from ml.recommender import get_recommendations
from config import ALL_FEATURES, RAW_FEATURES, RISK_THRESHOLDS

router = APIRouter()


def _get_risk_level(score: int) -> str:
    """Classify burnout score into risk level."""
    if score < RISK_THRESHOLDS["low"]:
        return "LOW"
    elif score < RISK_THRESHOLDS["medium"]:
        return "MEDIUM"
    else:
        return "HIGH"


@router.post("/predict", response_model=PredictionResponse)
async def predict_burnout(data: StudentFeatures):
    """
    Predict student burnout risk from behavioral and academic features.

    Returns burnout score (0–100), risk level, key factors, and suggestions.
    """
    from main import app_state

    if app_state["model"] is None or app_state["scaler"] is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please train the model first via POST /api/train",
        )

    try:
        # ── Step 1: Build input DataFrame ────────────────────────
        raw_dict = {
            "study_hours": data.study_hours,
            "sleep_hours": data.sleep_hours,
            "screen_time": data.screen_time,
            "assignments_per_week": data.assignments_per_week,
            "attendance": data.attendance,
            "cgpa": data.cgpa,
            "stress_level": data.stress_level,
            "physical_activity": data.physical_activity,
            "social_interaction": data.social_interaction,
        }
        input_df = pd.DataFrame([raw_dict])

        # ── Step 2: Add engineered features ──────────────────────
        input_df = add_engineered_features(input_df)

        # ── Step 3: Scale features ───────────────────────────────
        feature_df = input_df[ALL_FEATURES]
        scaled = app_state["scaler"].transform(feature_df)

        # ── Step 4: Predict ──────────────────────────────────────
        model = app_state["model"]
        proba = model.predict_proba(scaled)[0][1]  # Probability of burnout
        burnout_score = int(round(proba * 100))

        # ── Step 5: NLP sentiment adjustment (optional) ──────────
        sentiment_result = None
        if data.mood_text:
            sentiment_result = analyze_sentiment(data.mood_text)
            adjustment = get_burnout_adjustment(sentiment_result)
            burnout_score = int(np.clip(burnout_score + adjustment, 0, 100))

        # ── Step 6: Anomaly detection ────────────────────────────
        anomaly_result = None
        if app_state.get("anomaly_model") is not None:
            anomaly_result = detect_anomaly(app_state["anomaly_model"], scaled)

        # ── Step 7: Get risk level and key factors ───────────────
        risk_level = _get_risk_level(burnout_score)

        # Use feature importance to determine key factors
        feature_importance = dict(
            zip(ALL_FEATURES, abs(scaled[0]))
        )
        sorted_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)
        key_factors = [f[0] for f in sorted_features[:3]]

        # ── Step 8: Get recommendations ──────────────────────────
        recs = get_recommendations(raw_dict, top_factors=key_factors)

        # ── Step 9: Build response ───────────────────────────────
        engineered = {
            "burnout_index": float(input_df["burnout_index"].iloc[0]),
            "sleep_stability": float(input_df["sleep_stability"].iloc[0]),
            "workload_pressure": float(input_df["workload_pressure"].iloc[0]),
            "engagement_score": float(input_df["engagement_score"].iloc[0]),
        }

        return PredictionResponse(
            burnout_score=burnout_score,
            risk_level=risk_level,
            key_factors=key_factors,
            engineered_features=engineered,
            sentiment=sentiment_result,
            anomaly=anomaly_result,
            suggestions=recs["all_suggestions"][:5],
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")
