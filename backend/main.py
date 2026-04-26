"""
Student Burnout Prediction & Early Intervention System
=======================================================
FastAPI Backend Application

Provides ML-powered burnout risk assessment with:
- Multi-model prediction (LR, RF, XGBoost)
- SHAP explainability
- NLP sentiment analysis
- Anomaly detection
- Personalized recommendations
"""

import joblib
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import CORS_ORIGINS, MODELS_DIR
from api.routes import predict, train, explain, recommend

# ── Global Application State ────────────────────────────────────
# Stores loaded models and scaler for use across endpoints
app_state = {
    "model": None,
    "scaler": None,
    "feature_names": None,
    "anomaly_model": None,
    "X_test": None,
    "is_trained": False,
}


def load_saved_models():
    """Attempt to load previously saved model artifacts on startup."""
    model_path = MODELS_DIR / "best_model.joblib"
    scaler_path = MODELS_DIR / "scaler.joblib"
    anomaly_path = MODELS_DIR / "anomaly_detector.joblib"

    if model_path.exists() and scaler_path.exists():
        try:
            app_state["model"] = joblib.load(model_path)
            app_state["scaler"] = joblib.load(scaler_path)
            app_state["is_trained"] = True
            print(f"✅ Loaded model from {model_path}")
            print(f"✅ Loaded scaler from {scaler_path}")

            if anomaly_path.exists():
                app_state["anomaly_model"] = joblib.load(anomaly_path)
                print(f"✅ Loaded anomaly detector from {anomaly_path}")

        except Exception as e:
            print(f"⚠️ Failed to load saved models: {e}")
            print("   Models will need to be trained via POST /api/train")
    else:
        print("ℹ️ No saved models found. Train models via POST /api/train")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown lifecycle."""
    # ── Startup ──────────────────────────────────────────────────
    print("\n" + "=" * 60)
    print("🧠 Student Burnout Prediction System - Starting Up")
    print("=" * 60)
    load_saved_models()
    print("=" * 60 + "\n")
    yield
    # ── Shutdown ─────────────────────────────────────────────────
    print("\n🔌 Shutting down...")


# ── Create FastAPI Application ───────────────────────────────────
app = FastAPI(
    title="Student Burnout Prediction API",
    description=(
        "ML-powered student burnout risk assessment with explainable AI, "
        "sentiment analysis, anomaly detection, and personalized recommendations."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

# ── CORS Middleware ──────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Register Routers ────────────────────────────────────────────
app.include_router(predict.router, prefix="/api", tags=["Prediction"])
app.include_router(train.router,   prefix="/api", tags=["Training"])
app.include_router(explain.router, prefix="/api", tags=["Explainability"])
app.include_router(recommend.router, prefix="/api", tags=["Recommendations"])


# ── Health Check ─────────────────────────────────────────────────
@app.get("/", tags=["Health"])
async def root():
    """Health check and API status."""
    return {
        "status": "online",
        "service": "Student Burnout Prediction API",
        "version": "1.0.0",
        "model_loaded": app_state["is_trained"],
        "docs": "/docs",
    }


@app.get("/api/status", tags=["Health"])
async def get_status():
    """Detailed system status."""
    return {
        "model_loaded": app_state["is_trained"],
        "model_type": type(app_state["model"]).__name__ if app_state["model"] else None,
        "scaler_loaded": app_state["scaler"] is not None,
        "anomaly_detector_loaded": app_state["anomaly_model"] is not None,
        "feature_count": len(app_state["feature_names"]) if app_state["feature_names"] else 0,
    }
