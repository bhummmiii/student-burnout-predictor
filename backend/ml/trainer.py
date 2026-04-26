"""
Model Training & Comparison Module
====================================
Trains Logistic Regression, Random Forest, and XGBoost classifiers.
Compares performance metrics and selects the best model.
"""

import joblib
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
)
from xgboost import XGBClassifier


def get_models(random_state: int = 42) -> dict:
    """Return a dictionary of model instances to train."""
    return {
        "Logistic Regression": LogisticRegression(
            max_iter=1000,
            random_state=random_state,
            class_weight="balanced",
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=200,
            max_depth=10,
            random_state=random_state,
            class_weight="balanced",
            n_jobs=-1,
        ),
        "XGBoost": XGBClassifier(
            n_estimators=200,
            max_depth=6,
            learning_rate=0.1,
            random_state=random_state,
            eval_metric="logloss",
            use_label_encoder=False,
        ),
    }


def evaluate_model(model, X_test, y_test) -> dict:
    """
    Compute classification metrics for a trained model.

    Returns:
        Dictionary of metric name → value.
    """
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]

    return {
        "accuracy": round(accuracy_score(y_test, y_pred), 4),
        "precision": round(precision_score(y_test, y_pred, zero_division=0), 4),
        "recall": round(recall_score(y_test, y_pred, zero_division=0), 4),
        "f1_score": round(f1_score(y_test, y_pred, zero_division=0), 4),
        "roc_auc": round(roc_auc_score(y_test, y_proba), 4),
    }


def train_and_compare(
    X_train: pd.DataFrame,
    X_test: pd.DataFrame,
    y_train: pd.Series,
    y_test: pd.Series,
    models_dir: str = None,
    random_state: int = 42,
) -> dict:
    """
    Train all models, compare metrics, and select the best one.

    Args:
        X_train, X_test: Scaled feature matrices.
        y_train, y_test: Target labels.
        models_dir: Directory to save model artifacts.
        random_state: Random seed.

    Returns:
        Dictionary with comparison results, best model name, and trained models.
    """
    print("\n🤖 Training models...")
    models = get_models(random_state)
    results = {}
    trained_models = {}

    for name, model in models.items():
        print(f"\n  Training {name}...")
        model.fit(X_train, y_train)
        metrics = evaluate_model(model, X_test, y_test)
        results[name] = metrics
        trained_models[name] = model

        print(f"    Accuracy: {metrics['accuracy']:.4f}")
        print(f"    F1-Score: {metrics['f1_score']:.4f}")
        print(f"    ROC-AUC:  {metrics['roc_auc']:.4f}")

    # ── Select best model by F1-score ────────────────────────────
    best_name = max(results, key=lambda k: results[k]["f1_score"])
    best_model = trained_models[best_name]
    print(f"\n🏆 Best model: {best_name} (F1={results[best_name]['f1_score']:.4f})")

    # ── Save models ──────────────────────────────────────────────
    if models_dir:
        models_path = Path(models_dir)
        models_path.mkdir(parents=True, exist_ok=True)

        # Save best model
        joblib.dump(best_model, models_path / "best_model.joblib")
        print(f"  ↳ Best model saved to {models_path / 'best_model.joblib'}")

        # Save all models
        for name, model in trained_models.items():
            safe_name = name.lower().replace(" ", "_")
            joblib.dump(model, models_path / f"{safe_name}.joblib")

    return {
        "comparison": results,
        "best_model_name": best_name,
        "best_model": best_model,
        "all_models": trained_models,
    }
