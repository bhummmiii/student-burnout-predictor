"""
Synthetic Student Dataset Generator
====================================
Generates realistic student behavioral and academic data for burnout prediction.
Includes controlled noise and missing values to simulate real-world data.
"""

import numpy as np
import pandas as pd
from pathlib import Path


def generate_dataset(n_samples: int = 2000, output_path: str = None) -> pd.DataFrame:
    """
    Generate a synthetic student dataset with realistic distributions.

    Args:
        n_samples: Number of student records to generate.
        output_path: Optional path to save the CSV file.

    Returns:
        DataFrame with student features and burnout labels.
    """
    np.random.seed(42)

    # ── Generate base features with realistic distributions ──────
    data = {
        "student_id": [f"STU_{i:04d}" for i in range(1, n_samples + 1)],
        # Academic features
        "study_hours": np.clip(np.random.normal(6, 2.5, n_samples), 1, 14).round(1),
        "assignments_per_week": np.random.randint(1, 11, n_samples),
        "attendance": np.clip(np.random.normal(75, 15, n_samples), 40, 100).round(1),
        "cgpa": np.clip(np.random.normal(7, 1.5, n_samples), 2.0, 10.0).round(2),
        # Behavioral features
        "sleep_hours": np.clip(np.random.normal(6.5, 1.5, n_samples), 3, 10).round(1),
        "screen_time": np.clip(np.random.normal(5, 2, n_samples), 1, 12).round(1),
        "physical_activity": np.random.randint(0, 8, n_samples),
        # Psychological features
        "stress_level": np.random.randint(1, 11, n_samples),
        "social_interaction": np.random.randint(1, 11, n_samples),
    }

    df = pd.DataFrame(data)

    # ── Introduce realistic missing values (~2%) ─────────────────
    cols_with_missing = ["sleep_hours", "screen_time", "physical_activity", "attendance"]
    for col in cols_with_missing:
        mask = np.random.random(n_samples) < 0.02
        df.loc[mask, col] = np.nan

    # ── Generate burnout label from weighted formula + noise ─────
    # Higher score → more likely to burn out
    burnout_score = (
        0.25 * df["stress_level"].fillna(5) / 10
        + 0.20 * (1 - df["sleep_hours"].fillna(6.5) / 10)
        + 0.15 * df["screen_time"].fillna(5) / 12
        + 0.10 * df["study_hours"] / 14
        + 0.10 * df["assignments_per_week"] / 10
        + 0.08 * (1 - df["physical_activity"].fillna(3) / 7)
        + 0.07 * (1 - df["social_interaction"] / 10)
        + 0.05 * (1 - df["attendance"].fillna(75) / 100)
    )

    noise = np.random.normal(0, 0.05, n_samples)
    burnout_probability = np.clip(burnout_score + noise, 0, 1)

    # Binary label: 1 = burnout, 0 = no burnout
    df["burnout_label"] = (burnout_probability > 0.45).astype(int)

    # ── Save to CSV ──────────────────────────────────────────────
    if output_path:
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output, index=False)
        print(f"✅ Dataset saved to {output} ({len(df)} records)")

    return df


# ── Standalone execution ─────────────────────────────────────────
if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from config import DATA_DIR

    df = generate_dataset(2000, DATA_DIR / "synthetic_students.csv")
    print(f"\nDataset shape: {df.shape}")
    print(f"\nBurnout distribution:\n{df['burnout_label'].value_counts()}")
    print(f"\nFeature statistics:\n{df.describe().round(2)}")
