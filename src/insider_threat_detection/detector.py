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

FEATURE_LABELS = {
    "hour": "unusual hour",
    "day_of_week": "unusual day",
    "login_count": "login volume",
    "file_access_count": "file-access volume",
    "email_count": "email volume",
    "role_risk_score": "role-risk score",
}


@dataclass
class SupervisedEvaluation:
    confusion_matrix: list[list[int]]
    classification_report: dict
    feature_importance: dict[str, float]


def validate_columns(data: pd.DataFrame, required_columns=FEATURE_COLUMNS):
    missing = [column for column in required_columns if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")

    if data.empty:
        raise ValueError("Input data must contain at least one session")

    invalid = [
        column
        for column in required_columns
        if not pd.api.types.is_numeric_dtype(data[column])
    ]
    if invalid:
        raise ValueError(f"Non-numeric feature columns: {', '.join(invalid)}")

    null_columns = [column for column in required_columns if data[column].isna().any()]
    if null_columns:
        raise ValueError(f"Missing feature values in: {', '.join(null_columns)}")


def train_isolation_forest(data: pd.DataFrame, contamination=0.2, random_state=42):
    validate_columns(data)
    if not 0 < contamination <= 0.5:
        raise ValueError("contamination must be greater than 0 and at most 0.5")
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

    score_min = scored["anomaly_score"].min()
    score_max = scored["anomaly_score"].max()
    score_range = score_max - score_min
    if score_range == 0:
        scored["risk_score"] = 0.0
    else:
        scored["risk_score"] = (
            (score_max - scored["anomaly_score"]) / score_range * 100
        ).round(1)

    scored["priority"] = "low"
    review_mask = scored["anomaly"] == -1
    scored.loc[review_mask, "priority"] = scored.loc[review_mask, "risk_score"].map(
        lambda value: "high" if value >= 75 else "medium"
    )
    scored["risk_factors"] = _explain_feature_deviations(data)
    return scored


def _explain_feature_deviations(data: pd.DataFrame):
    features = data[FEATURE_COLUMNS].astype(float)
    medians = features.median()
    scale = (features - medians).abs().median()
    fallback_scale = features.std(ddof=0)
    scale = scale.where(scale > 0, fallback_scale).replace(0, 1.0)
    deviations = (features - medians).abs().divide(scale)

    explanations = []
    for index, row in deviations.iterrows():
        strongest = row.sort_values(ascending=False).head(3)
        factors = [
            f"{FEATURE_LABELS[column]}={data.at[index, column]:g}"
            for column, value in strongest.items()
            if value >= 1.0
        ]
        if not factors:
            column = strongest.index[0]
            factors = [f"{FEATURE_LABELS[column]}={data.at[index, column]:g}"]
        explanations.append("; ".join(factors))
    return explanations


def build_review_queue(scored_data: pd.DataFrame):
    required = [
        "anomaly",
        "anomaly_score",
        "risk_score",
        "priority",
        "risk_factors",
    ]
    missing = [column for column in required if column not in scored_data.columns]
    if missing:
        raise ValueError(f"Scored data is missing: {', '.join(missing)}")

    identity_columns = [
        column for column in ("session_id", "user_id") if column in scored_data.columns
    ]
    output_columns = identity_columns + [
        "priority",
        "risk_score",
        "anomaly_score",
        "risk_factors",
    ]
    return (
        scored_data.loc[scored_data["anomaly"] == -1, output_columns]
        .sort_values(["risk_score", "anomaly_score"], ascending=[False, True])
        .reset_index(drop=True)
    )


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
