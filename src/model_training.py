import os
from pathlib import Path

import joblib
import numpy as np

import pandas as pd

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


PROJECT_ROOT = Path(__file__).resolve().parents[1]

ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"


def main():
    training_data = joblib.load(filename=ARTIFACTS_DIR / "training_data.joblib")

    model = training_data["model"]
    X_train = training_data["X_train"]
    y_train = training_data["y_train"]
    X_test = training_data["X_test"]
    y_test = training_data["y_test"]

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(f"Model predictions: \n{predictions}" )
    print(f"Features: {training_data["feature_columns"]}")

    print(f"MAE: {mean_absolute_error(y_true=y_test, y_pred=predictions)}")
    print(f"MSE: {mean_squared_error(y_true=y_test, y_pred=predictions)}")

    print(f"RMSE: {np.sqrt(mean_squared_error(y_true=y_test, y_pred=predictions))}")

    print(f"r2_score: {r2_score(y_true=y_test, y_pred=predictions)}")

    model_path = ARTIFACTS_DIR / "linear_regression_model.joblib"

    joblib.dump(
        {
            "model": model,
            "feature_columns": training_data["feature_columns"]
        },
        model_path
    )

    print(f"Model saved to: {model_path}")

if __name__ == "__main__":
    main()



