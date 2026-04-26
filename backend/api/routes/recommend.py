"""
/recommend Endpoint
====================
Returns personalized burnout intervention suggestions
using hybrid rule-based + data-driven approach.
Also includes burnout trend simulation.
"""

import pandas as pd
import numpy as np
from fastapi import APIRouter, HTTPException

from api.schemas import StudentFeatures, RecommendResponse, TrendResponse
from ml.feature_engineering import add_engineered_features
from ml.recommender import get_recommendations
from ml.time_series import simulate_weekly_burnout
from config import ALL_FEATURES, RISK_THRESHOLDS

router = APIRouter()


@router.post("/recommend", response_model=RecommendResponse)
async def get_recommendations_endpoint(data: StudentFeatures):
    """
    Generate personalized burnout intervention recommendations.

    Combines rule-based thresholds with data-driven SHAP insights.
    """
    from main import app_state

    if app_state["model"] is None or app_state["scaler"] is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please train the model first via POST /api/train",
        )

    try:
        # Build input and get prediction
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
        input_df = add_engineered_features(input_df)

        feature_df = input_df[ALL_FEATURES]
        scaled = app_state["scaler"].transform(feature_df)

        model = app_state["model"]
        proba = model.predict_proba(scaled)[0][1]
        burnout_score = int(round(proba * 100))

        if burnout_score < RISK_THRESHOLDS["low"]:
            risk_level = "LOW"
        elif burnout_score < RISK_THRESHOLDS["medium"]:
            risk_level = "MEDIUM"
        else:
            risk_level = "HIGH"

        # Get key factors from scaled feature magnitudes
        feature_importance = dict(zip(ALL_FEATURES, abs(scaled[0])))
        sorted_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)
        top_factors = [f[0] for f in sorted_features[:5]]

        # Generate recommendations
        recs = get_recommendations(raw_dict, top_factors=top_factors)

        return RecommendResponse(
            urgent=recs["urgent"],
            important=recs["important"],
            general=recs["general"],
            total_suggestions=recs["total_suggestions"],
            burnout_score=burnout_score,
            risk_level=risk_level,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation failed: {str(e)}")


@router.post("/trend", response_model=TrendResponse)
async def get_burnout_trend(data: StudentFeatures):
    """
    Simulate and return weekly burnout trend based on current prediction.
    """
    from main import app_state

    if app_state["model"] is None or app_state["scaler"] is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please train the model first via POST /api/train",
        )

    try:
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
        input_df = add_engineered_features(input_df)

        feature_df = input_df[ALL_FEATURES]
        scaled = app_state["scaler"].transform(feature_df)

        proba = app_state["model"].predict_proba(scaled)[0][1]
        burnout_score = int(round(proba * 100))

        # Simulate weekly trend
        trend = simulate_weekly_burnout(burnout_score, weeks=8)

        return TrendResponse(
            weekly_scores=trend["weekly_scores"],
            week_labels=trend["week_labels"],
            trend=trend["daily_trend"]["trend"],
            base_score=trend["base_score"],
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Trend calculation failed: {str(e)}")
