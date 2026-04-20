import pandas as pd
import os
import joblib
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Paths
DATA_PATH = r"C://Users//geeth//OneDrive//Desktop//Projects//AQI//data//processed//clean.csv"
MODEL_PATH = r"C://Users//geeth//OneDrive//Desktop//Projects//AQI//models//aq_model.pkl"


def train_model():
    # Load dataset
    df = pd.read_csv(DATA_PATH)

    print("Dataset Preview:")
    print(df.head())
    print("\nDataset Shape:", df.shape)

    # Drop timestamp (not needed for MVP)
    if "timestamp" in df.columns:
        df = df.drop(columns=["timestamp"])

    # Check if required columns exist
    required_cols = [
        "lat", "lon", "pm25", "pm10", "no2",
        "so2", "co", "o3", "temp", "humidity", "aqi"
    ]

    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing column: {col}")

    # Features and target
    X = df[[
        "lat", "lon",
        "pm25", "pm10", "no2",
        "so2", "co", "o3",
        "temp", "humidity"
    ]]

    y = df["aqi"]

    # Handle small dataset
    if len(df) < 20:
        print("WARNING: Small dataset detected - training on full data (no split)")
        X_train, X_test = X, X
        y_train, y_test = y, y
    else:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

    # Model
    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    # Train
    model.fit(X_train, y_train)

    # Predict
    y_pred = model.predict(X_test)

    # Evaluation
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))

    print("\nModel Performance:")
    print("MAE :", round(mae, 2))
    print("RMSE:", round(rmse, 2))

    # Save model
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print("\nModel saved at:", MODEL_PATH)


if __name__ == "__main__":
    train_model()