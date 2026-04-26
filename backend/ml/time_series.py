"""
Time-Series Burnout Trend Module
==================================
Predicts burnout trends using rolling averages.
Simulates weekly burnout progression for visualization.
"""

import numpy as np
import pandas as pd


def compute_rolling_burnout(
    burnout_scores: list,
    window: int = 7,
) -> dict:
    """
    Compute rolling average burnout trend from a sequence of daily scores.

    Args:
        burnout_scores: List of daily burnout scores (0–100).
        window: Rolling window size (default 7 for weekly).

    Returns:
        Dictionary with raw scores, rolling average, and trend direction.
    """
    scores = pd.Series(burnout_scores)
    rolling_avg = scores.rolling(window=window, min_periods=1).mean().round(1)

    # Determine trend direction from last window
    if len(rolling_avg) >= 2:
        recent = rolling_avg.iloc[-1]
        previous = rolling_avg.iloc[-min(window, len(rolling_avg))]
        if recent > previous + 2:
            trend = "increasing"
        elif recent < previous - 2:
            trend = "decreasing"
        else:
            trend = "stable"
    else:
        trend = "insufficient_data"

    return {
        "raw_scores": [round(float(s), 1) for s in scores],
        "rolling_average": [round(float(r), 1) for r in rolling_avg],
        "trend": trend,
        "current_avg": round(float(rolling_avg.iloc[-1]), 1) if len(rolling_avg) > 0 else 0,
    }


def simulate_weekly_burnout(base_score: float, weeks: int = 8) -> dict:
    """
    Simulate weekly burnout scores based on a base prediction.
    Adds realistic variability to show progression over time.

    Args:
        base_score: Initial burnout score (0–100) from model prediction.
        weeks: Number of weeks to simulate.

    Returns:
        Dictionary with weekly scores, rolling trend, and labels.
    """
    np.random.seed(None)  # Allow variability each call

    # Generate daily scores for the period (7 days per week)
    total_days = weeks * 7
    daily_scores = []

    current = base_score
    for day in range(total_days):
        # Add natural daily fluctuation (-5 to +5)
        noise = np.random.normal(0, 3)
        # Slight drift toward the base score (mean reversion)
        drift = (base_score - current) * 0.05
        current = np.clip(current + noise + drift, 0, 100)
        daily_scores.append(round(current, 1))

    # Compute weekly averages
    weekly_scores = []
    week_labels = []
    for w in range(weeks):
        start = w * 7
        end = start + 7
        week_avg = np.mean(daily_scores[start:end])
        weekly_scores.append(round(float(week_avg), 1))
        week_labels.append(f"Week {w + 1}")

    # Get rolling trend on weekly data
    trend_data = compute_rolling_burnout(daily_scores, window=7)

    return {
        "weekly_scores": weekly_scores,
        "week_labels": week_labels,
        "daily_trend": trend_data,
        "base_score": base_score,
    }
