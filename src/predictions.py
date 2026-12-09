from pathlib import Path

import joblib
import pandas as pd

import ipdb

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "artifacts" / "linear_regression_model.joblib"


def load_model():
    artifacts = joblib.load(MODEL_PATH)
    # ipdb.set_trace()
    return artifacts["model"], artifacts["feature_columns"]


def predict_prices(data, model, feature_columns):
    missing = [
        col for col in feature_columns if col not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing required column features: {missing}")

    return model.predict(data[feature_columns])


def main():
    model, feature_columns = load_model()
    training_data = joblib.load(PROJECT_ROOT / "artifacts" / "training_data.joblib")

    houses = training_data["X_test"].tail(5).copy()
    houses["Predicted Price"] = predict_prices(houses, model, feature_columns)
    print(houses.to_string(index=False))
    ipdb.set_trace()


if __name__ == "__main__":
    main()





# load_model()