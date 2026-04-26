"""
Pydantic Schemas for API Request/Response Validation
======================================================
"""

from pydantic import BaseModel, Field
from typing import Optional


# ── Request Models ───────────────────────────────────────────────

class StudentFeatures(BaseModel):
    """Input features for a single student."""
    study_hours: float = Field(..., ge=1, le=14, description="Daily study hours")
    sleep_hours: float = Field(..., ge=3, le=10, description="Daily sleep hours")
    screen_time: float = Field(..., ge=1, le=12, description="Daily screen time hours")
    assignments_per_week: int = Field(..., ge=1, le=10, description="Weekly assignments")
    attendance: float = Field(..., ge=40, le=100, description="Attendance percentage")
    cgpa: float = Field(..., ge=2.0, le=10.0, description="Cumulative GPA")
    stress_level: int = Field(..., ge=1, le=10, description="Self-reported stress (1-10)")
    physical_activity: int = Field(..., ge=0, le=7, description="Days of exercise per week")
    social_interaction: int = Field(..., ge=1, le=10, description="Social activity level (1-10)")
    mood_text: Optional[str] = Field(None, description="Optional free-text mood description")


class TrainRequest(BaseModel):
    """Request to trigger model training."""
    n_samples: Optional[int] = Field(2000, ge=100, le=10000)
    test_size: Optional[float] = Field(0.2, ge=0.1, le=0.4)


# ── Response Models ──────────────────────────────────────────────

class EngineeredFeaturesResponse(BaseModel):
    burnout_index: float
    sleep_stability: float
    workload_pressure: float
    engagement_score: float


class SentimentResponse(BaseModel):
    polarity: float
    subjectivity: float
    mood: str
    mood_emoji: str
    summary: str


class AnomalyResponse(BaseModel):
    is_anomaly: bool
    anomaly_score: float
    severity: str
    message: str


class PredictionResponse(BaseModel):
    burnout_score: int = Field(..., ge=0, le=100)
    risk_level: str
    key_factors: list[str]
    engineered_features: EngineeredFeaturesResponse
    sentiment: Optional[SentimentResponse] = None
    anomaly: Optional[AnomalyResponse] = None
    suggestions: list[str]


class FeatureImportance(BaseModel):
    feature: str
    importance: float


class ExplainResponse(BaseModel):
    burnout_score: int
    risk_level: str
    base_value: float
    feature_effects: list[dict]
    top_factors: list[str]
    feature_importance: list[FeatureImportance]


class ModelMetrics(BaseModel):
    accuracy: float
    precision: float
    recall: float
    f1_score: float
    roc_auc: float


class TrainResponse(BaseModel):
    status: str
    best_model: str
    comparison: dict[str, ModelMetrics]
    message: str


class RecommendResponse(BaseModel):
    urgent: list[str]
    important: list[str]
    general: list[str]
    total_suggestions: int
    burnout_score: int
    risk_level: str


class TrendResponse(BaseModel):
    weekly_scores: list[float]
    week_labels: list[str]
    trend: str
    base_score: float
