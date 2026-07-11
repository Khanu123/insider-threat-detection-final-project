from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split


FEATURE_COLUMNS = [
    "hour",
    "day_of_week",
    "login_count",
    "file_access_count",
    "email_count",
    "role_risk_score",
]


@dataclass
class SupervisedEvaluation:
    confusion_matrix: list[list[int]]
    classification_report: dict
    feature_importance: dict[str, float]


def validate_columns(data: pd.DataFrame, required_columns=FEATURE_COLUMNS):
    missing = [column for column in required_columns if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")


def train_isolation_forest(data: pd.DataFrame, contamination=0.2, random_state=42):
    validate_columns(data)
    model = IsolationForest(
        contamination=contamination,
        random_state=random_state,
    )
    model.fit(data[FEATURE_COLUMNS])
    return model


def score_sessions(data: pd.DataFrame, model: IsolationForest):
    validate_columns(data)
    scored = data.copy()
    scored["anomaly"] = model.predict(scored[FEATURE_COLUMNS])
    scored["anomaly_score"] = model.decision_function(scored[FEATURE_COLUMNS])
    scored["analyst_label"] = scored["anomaly"].map({1: "normal", -1: "review"})
    return scored


def evaluate_random_forest(data: pd.DataFrame, random_state=42):
    validate_columns(data)
    if "label" not in data.columns:
        raise ValueError("Missing required column: label")

    x_train, x_test, y_train, y_test = train_test_split(
        data[FEATURE_COLUMNS],
        data["label"],
        test_size=0.3,
        random_state=random_state,
        stratify=data["label"],
    )
    model = RandomForestClassifier(n_estimators=100, random_state=random_state)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    importances = dict(zip(FEATURE_COLUMNS, model.feature_importances_))
    return SupervisedEvaluation(
        confusion_matrix=confusion_matrix(y_test, predictions).tolist(),
        classification_report=classification_report(
            y_test,
            predictions,
            output_dict=True,
            zero_division=0,
        ),
        feature_importance=dict(
            sorted(importances.items(), key=lambda item: item[1], reverse=True)
        ),
    )
