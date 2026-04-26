"""
Application Configuration
Central configuration for paths, database, and model settings.
"""

import os
from pathlib import Path

# ── Directory Paths ──────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent          # backend/
PROJECT_ROOT = BASE_DIR.parent                      # project root
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = BASE_DIR / "models"

# Ensure directories exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)

# ── Dataset ──────────────────────────────────────────────────────
DATASET_PATH = DATA_DIR / "synthetic_students.csv"
N_SAMPLES = 2000

# ── MongoDB (Optional) ──────────────────────────────────────────
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "burnout_predictor")

# ── CORS ─────────────────────────────────────────────────────────
CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173,http://localhost:5174,http://localhost:3000,http://127.0.0.1:5173,http://127.0.0.1:5174,http://[::1]:5173,http://[::1]:5174"
).split(",")

# ── Model Training ──────────────────────────────────────────────
RANDOM_STATE = 42
TEST_SIZE = 0.2

# ── Feature Configuration ───────────────────────────────────────
RAW_FEATURES = [
    "study_hours", "sleep_hours", "screen_time",
    "assignments_per_week", "attendance", "cgpa",
    "stress_level", "physical_activity", "social_interaction",
]

ENGINEERED_FEATURES = [
    "burnout_index", "sleep_stability",
    "workload_pressure", "engagement_score",
]

ALL_FEATURES = RAW_FEATURES + ENGINEERED_FEATURES

# ── Risk Thresholds ─────────────────────────────────────────────
RISK_THRESHOLDS = {"low": 40, "medium": 70}  # score < 40 = Low, < 70 = Medium, else High
