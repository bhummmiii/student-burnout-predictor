"""
/explain Endpoint
==================
Returns SHAP-based explanation for a burnout prediction,
including per-feature contributions and global feature importance.
"""

import pandas as pd
import numpy as np
from fastapi import APIRouter, HTTPException

from api.schemas import StudentFeatures, ExplainResponse
from ml.feature_engineering import add_engineered_features
from ml.explainer import explain_prediction, get_feature_importance
from config import ALL_FEATURES, RISK_THRESHOLDS

router = APIRouter()


@router.post("/explain", response_model=ExplainResponse)
async def explain_burnout(data: StudentFeatures):
    """
    Explain a burnout prediction using SHAP values.

    Returns per-feature SHAP contributions, top factors,
    and global feature importance ranking.
    """
    from main import app_state

    if app_state["model"] is None or app_state["scaler"] is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please train the model first via POST /api/train",
        )

    try:
        # ── Build input and predict ──────────────────────────────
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
        scaled = pd.DataFrame(
            app_state["scaler"].transform(feature_df),
            columns=ALL_FEATURES,
        )

        # Get prediction
        model = app_state["model"]
        proba = model.predict_proba(scaled)[0][1]
        burnout_score = int(round(proba * 100))

        if burnout_score < RISK_THRESHOLDS["low"]:
            risk_level = "LOW"
        elif burnout_score < RISK_THRESHOLDS["medium"]:
            risk_level = "MEDIUM"
        else:
            risk_level = "HIGH"

        # ── SHAP Explanation ─────────────────────────────────────
        X_bg = app_state.get("X_test")
        explanation = explain_prediction(model, scaled, ALL_FEATURES, X_bg)

        # ── Global Feature Importance ────────────────────────────
        importance = []
        if X_bg is not None:
            importance = get_feature_importance(model, X_bg, ALL_FEATURES)

        return ExplainResponse(
            burnout_score=burnout_score,
            risk_level=risk_level,
            base_value=explanation["base_value"],
            feature_effects=explanation["feature_effects"],
            top_factors=explanation["top_factors"],
            feature_importance=importance[:10],  # Top 10
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Explanation failed: {str(e)}")
