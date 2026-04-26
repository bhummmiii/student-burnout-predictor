"""
Data Preprocessing Module
==========================
Handles missing value imputation, feature scaling, and train/test splitting.
Saves the fitted scaler for use during inference.
"""

import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Impute missing values using median for numeric columns.

    Args:
        df: Raw DataFrame with potential NaN values.

    Returns:
        DataFrame with no missing values.
    """
    df = df.copy()
    numeric_cols = df.select_dtypes(include=[np.number]).columns

    for col in numeric_cols:
        if df[col].isnull().any():
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            print(f"  ↳ Imputed {col} with median = {median_val:.2f}")

    return df


def scale_features(
    X_train: pd.DataFrame,
    X_test: pd.DataFrame,
    scaler_path: str = None,
) -> tuple:
    """
    Fit StandardScaler on training data and transform both sets.

    Args:
        X_train: Training feature matrix.
        X_test: Test feature matrix.
        scaler_path: Optional path to save the fitted scaler.

    Returns:
        (X_train_scaled, X_test_scaled, scaler)
    """
    scaler = StandardScaler()
    X_train_scaled = pd.DataFrame(
        scaler.fit_transform(X_train),
        columns=X_train.columns,
        index=X_train.index,
    )
    X_test_scaled = pd.DataFrame(
        scaler.transform(X_test),
        columns=X_test.columns,
        index=X_test.index,
    )

    if scaler_path:
        path = Path(scaler_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(scaler, path)
        print(f"  ↳ Scaler saved to {path}")

    return X_train_scaled, X_test_scaled, scaler


def prepare_data(
    df: pd.DataFrame,
    feature_cols: list,
    target_col: str = "burnout_label",
    test_size: float = 0.2,
    random_state: int = 42,
    scaler_path: str = None,
) -> dict:
    """
    Full preprocessing pipeline: impute → split → scale.

    Args:
        df: DataFrame with features and target.
        feature_cols: List of feature column names to use.
        target_col: Name of the target column.
        test_size: Fraction for test set.
        random_state: Random seed for reproducibility.
        scaler_path: Optional path to save the fitted scaler.

    Returns:
        Dictionary with X_train, X_test, y_train, y_test, scaler, feature_names.
    """
    print("📊 Preprocessing data...")

    # Step 1: Handle missing values
    df = handle_missing_values(df)

    # Step 2: Separate features and target
    X = df[feature_cols].copy()
    y = df[target_col].copy()

    print(f"  ↳ Features: {len(feature_cols)} columns")
    print(f"  ↳ Target distribution: {dict(y.value_counts())}")

    # Step 3: Train/test split (stratified to maintain class balance)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    print(f"  ↳ Train: {len(X_train)} | Test: {len(X_test)}")

    # Step 4: Scale features
    X_train_scaled, X_test_scaled, scaler = scale_features(
        X_train, X_test, scaler_path=scaler_path
    )

    return {
        "X_train": X_train_scaled,
        "X_test": X_test_scaled,
        "y_train": y_train,
        "y_test": y_test,
        "scaler": scaler,
        "feature_names": feature_cols,
    }
