"""
/train Endpoint
================
Triggers full ML training pipeline: data generation → feature engineering
→ preprocessing → model training → comparison → best model selection.
"""

import pandas as pd
from fastapi import APIRouter, HTTPException

from api.schemas import TrainRequest, TrainResponse
from ml.data_generator import generate_dataset
from ml.feature_engineering import add_engineered_features
from ml.preprocessing import prepare_data
from ml.trainer import train_and_compare
from ml.anomaly import train_anomaly_detector
from config import (
    DATASET_PATH, MODELS_DIR, ALL_FEATURES,
    RANDOM_STATE, N_SAMPLES,
)

router = APIRouter()


@router.post("/train", response_model=TrainResponse)
async def train_models(request: TrainRequest = TrainRequest()):
    """
    Train all ML models, compare performance, and save the best one.

    This endpoint:
    1. Generates synthetic data if none exists
    2. Applies feature engineering
    3. Preprocesses and splits data
    4. Trains Logistic Regression, Random Forest, and XGBoost
    5. Selects the best model by F1-score
    6. Saves model artifacts
    """
    from main import app_state

    try:
        n_samples = request.n_samples or N_SAMPLES
        test_size = request.test_size or 0.2

        # ── Step 1: Generate or load dataset ─────────────────────
        if DATASET_PATH.exists():
            print(f"📂 Loading existing dataset from {DATASET_PATH}")
            df = pd.read_csv(DATASET_PATH)
        else:
            print(f"🔄 Generating new dataset with {n_samples} samples...")
            df = generate_dataset(n_samples, str(DATASET_PATH))

        # ── Step 2: Feature engineering ──────────────────────────
        df = add_engineered_features(df)

        # ── Step 3: Preprocess ───────────────────────────────────
        prep = prepare_data(
            df=df,
            feature_cols=ALL_FEATURES,
            target_col="burnout_label",
            test_size=test_size,
            random_state=RANDOM_STATE,
            scaler_path=str(MODELS_DIR / "scaler.joblib"),
        )

        # ── Step 4: Train and compare models ─────────────────────
        results = train_and_compare(
            X_train=prep["X_train"],
            X_test=prep["X_test"],
            y_train=prep["y_train"],
            y_test=prep["y_test"],
            models_dir=str(MODELS_DIR),
            random_state=RANDOM_STATE,
        )

        # ── Step 5: Train anomaly detector ───────────────────────
        anomaly_model = train_anomaly_detector(
            X=prep["X_train"],
            save_path=str(MODELS_DIR / "anomaly_detector.joblib"),
            random_state=RANDOM_STATE,
        )

        # ── Step 6: Update app state ─────────────────────────────
        app_state["model"] = results["best_model"]
        app_state["scaler"] = prep["scaler"]
        app_state["feature_names"] = prep["feature_names"]
        app_state["anomaly_model"] = anomaly_model
        app_state["X_test"] = prep["X_test"]
        app_state["is_trained"] = True

        # ── Step 7: Build response ───────────────────────────────
        return TrainResponse(
            status="success",
            best_model=results["best_model_name"],
            comparison=results["comparison"],
            message=f"Training complete. Best model: {results['best_model_name']} "
                    f"(F1={results['comparison'][results['best_model_name']]['f1_score']:.4f})",
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Training failed: {str(e)}")
