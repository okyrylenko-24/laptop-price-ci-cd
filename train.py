from pathlib import Path

import pandas as pd
import joblib

from sklearn.feature_extraction import DictVectorizer
from sklearn.tree import DecisionTreeRegressor
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error


def train_model():
    url = (
        "https://raw.githubusercontent.com/"
        "alexeygrigorev/datasets/master/laptops.csv"
    )

    df = pd.read_csv(url)

    df = df[["CPU", "RAM", "Storage", "GPU", "Final Price"]].copy()
    df["GPU"] = df["GPU"].fillna("Not specified")
    df = df.dropna()

    print(f"Loaded laptops: {len(df)}")

    X = df.drop(columns=["Final Price"]).to_dict("records")
    y = df["Final Price"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42
    )

    regressor = make_pipeline(
        DictVectorizer(),
        DecisionTreeRegressor(
            max_depth=8,
            random_state=42
        )
    )

    regressor.fit(X_train, y_train)

    predictions = regressor.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)

    model_path = Path(__file__).with_name("model.joblib")
    joblib.dump(regressor, model_path)

    print(f"Training samples: {len(X_train)}")
    print(f"Testing samples: {len(X_test)}")
    print(f"Mean absolute error: {mae:.2f} EUR")
    print("Model saved successfully")


if __name__ == "__main__":
    train_model()