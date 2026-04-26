"""
Explainable AI Module (SHAP)
=============================
Provides global feature importance and per-prediction explanations
using SHAP (SHapley Additive exPlanations).
"""

import shap
import numpy as np
import pandas as pd


def get_shap_explainer(model, X_background: pd.DataFrame = None):
    """
    Create appropriate SHAP explainer based on model type.

    Args:
        model: Trained sklearn/xgboost model.
        X_background: Background dataset for KernelExplainer fallback.

    Returns:
        SHAP Explainer instance.
    """
    model_type = type(model).__name__

    if model_type in ("RandomForestClassifier", "XGBClassifier"):
        return shap.TreeExplainer(model)
    elif X_background is not None:
        # Fallback to KernelExplainer for linear/other models
        return shap.KernelExplainer(model.predict_proba, X_background[:100])
    else:
        raise ValueError(f"Cannot create explainer for {model_type} without background data")


def get_feature_importance(model, X_data: pd.DataFrame, feature_names: list) -> list:
    """
    Compute global SHAP feature importance (mean |SHAP value|).

    Args:
        model: Trained model.
        X_data: Feature matrix (use test set or sample).
        feature_names: List of feature column names.

    Returns:
        Sorted list of dicts: [{"feature": name, "importance": value}, ...]
    """
    try:
        explainer = get_shap_explainer(model, X_data)
        shap_values = explainer.shap_values(X_data)

        # Handle multi-output (binary classification returns list of 2 arrays)
        if isinstance(shap_values, list):
            shap_values = shap_values[1]  # Use positive class

        mean_abs_shap = np.abs(shap_values).mean(axis=0)

        importance_list = []
        for i, name in enumerate(feature_names):
            importance_list.append({
                "feature": name,
                "importance": round(float(mean_abs_shap[i]), 4),
            })

        importance_list.sort(key=lambda x: x["importance"], reverse=True)
        return importance_list

    except Exception as e:
        print(f"⚠️ SHAP feature importance failed: {e}")
        # Fallback: use model's built-in feature importance if available
        if hasattr(model, "feature_importances_"):
            importances = model.feature_importances_
            importance_list = [
                {"feature": name, "importance": round(float(imp), 4)}
                for name, imp in zip(feature_names, importances)
            ]
            importance_list.sort(key=lambda x: x["importance"], reverse=True)
            return importance_list
        return []


def explain_prediction(
    model,
    input_data: pd.DataFrame,
    feature_names: list,
    X_background: pd.DataFrame = None,
) -> dict:
    """
    Explain a single prediction using SHAP values.

    Args:
        model: Trained model.
        input_data: Single-row DataFrame with features.
        feature_names: List of feature column names.
        X_background: Background data for KernelExplainer.

    Returns:
        Dictionary with base_value, shap_values per feature, and top factors.
    """
    try:
        explainer = get_shap_explainer(model, X_background)
        shap_values = explainer.shap_values(input_data)

        # Handle multi-output
        if isinstance(shap_values, list):
            shap_values = shap_values[1]  # Positive class
            base_value = explainer.expected_value[1]
        else:
            base_value = float(explainer.expected_value)

        # Single prediction: shape is (1, n_features)
        sv = shap_values[0] if shap_values.ndim > 1 else shap_values

        # Build per-feature breakdown
        feature_effects = []
        for i, name in enumerate(feature_names):
            feature_effects.append({
                "feature": name,
                "shap_value": round(float(sv[i]), 4),
                "direction": "increases risk" if sv[i] > 0 else "decreases risk",
            })

        # Sort by absolute impact
        feature_effects.sort(key=lambda x: abs(x["shap_value"]), reverse=True)

        # Top 3 contributing factors
        top_factors = [f["feature"] for f in feature_effects[:3]]

        return {
            "base_value": round(float(base_value), 4),
            "feature_effects": feature_effects,
            "top_factors": top_factors,
        }

    except Exception as e:
        print(f"⚠️ SHAP explanation failed: {e}")
        return {
            "base_value": 0.5,
            "feature_effects": [],
            "top_factors": [],
            "error": str(e),
        }
