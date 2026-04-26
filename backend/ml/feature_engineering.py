"""
Feature Engineering Module
===========================
Creates advanced composite features from raw student data to improve
model accuracy and interpretability.

Engineered Features:
    - Burnout Index (BI): Weighted composite of stress-related factors
    - Sleep Stability Score: Deviation from ideal sleep duration
    - Workload Pressure: Ratio of academic load to recovery capacity
    - Engagement Score: Composite of participation and social activity
"""

import pandas as pd
import numpy as np


def compute_burnout_index(df: pd.DataFrame) -> pd.Series:
    """
    Burnout Index (BI) — 0 to 10 scale.

    Formula:
        BI = 0.30 * stress_level
           + 0.25 * (10 - sleep_hours)
           + 0.20 * screen_time_normalized
           + 0.15 * (10 - physical_activity_normalized)
           + 0.10 * (10 - social_interaction)

    Higher BI → higher burnout risk.
    """
    stress = df["stress_level"].fillna(5)
    sleep_inv = 10 - df["sleep_hours"].fillna(6.5)
    screen_norm = df["screen_time"].fillna(5) * (10 / 12)  # Normalize to 0–10
    phys_inv = 10 - df["physical_activity"].fillna(3) * (10 / 7)  # Normalize to 0–10
    social_inv = 10 - df["social_interaction"].fillna(5)

    bi = (
        0.30 * stress
        + 0.25 * sleep_inv
        + 0.20 * screen_norm
        + 0.15 * phys_inv
        + 0.10 * social_inv
    )
    return bi.clip(0, 10).round(2)


def compute_sleep_stability(df: pd.DataFrame) -> pd.Series:
    """
    Sleep Stability Score — 0 to 1 scale.

    Formula:
        SSS = 1 - |sleep_hours - 7.5| / 7.5

    Measures how close sleep is to the ideal 7.5 hours.
    Score of 1.0 = perfect sleep duration; 0.0 = extreme deviation.
    """
    sleep = df["sleep_hours"].fillna(6.5)
    stability = 1 - (np.abs(sleep - 7.5) / 7.5)
    return stability.clip(0, 1).round(3)


def compute_workload_pressure(df: pd.DataFrame) -> pd.Series:
    """
    Workload Pressure Metric — unbounded (typically 0–20).

    Formula:
        WP = (assignments_per_week × study_hours) / (sleep_hours + 1)

    High WP indicates heavy academic load with insufficient rest.
    The +1 in denominator prevents division by zero.
    """
    assignments = df["assignments_per_week"].fillna(5)
    study = df["study_hours"].fillna(6)
    sleep = df["sleep_hours"].fillna(6.5)

    wp = (assignments * study) / (sleep + 1)
    return wp.round(2)


def compute_engagement_score(df: pd.DataFrame) -> pd.Series:
    """
    Engagement Score — 0 to 10 scale.

    Formula:
        ES = 0.40 * (attendance / 10)
           + 0.30 * social_interaction
           + 0.30 * physical_activity_normalized

    Measures overall student engagement and well-being activities.
    """
    attendance_norm = df["attendance"].fillna(75) / 10  # Scale to 0–10
    social = df["social_interaction"].fillna(5)
    phys_norm = df["physical_activity"].fillna(3) * (10 / 7)  # Scale to 0–10

    es = 0.40 * attendance_norm + 0.30 * social + 0.30 * phys_norm
    return es.clip(0, 10).round(2)


def add_engineered_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add all engineered features to the DataFrame.

    Args:
        df: DataFrame with raw student features.

    Returns:
        DataFrame with 4 additional engineered feature columns.
    """
    df = df.copy()
    df["burnout_index"] = compute_burnout_index(df)
    df["sleep_stability"] = compute_sleep_stability(df)
    df["workload_pressure"] = compute_workload_pressure(df)
    df["engagement_score"] = compute_engagement_score(df)
    return df
