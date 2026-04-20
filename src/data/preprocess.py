import json
import pandas as pd
import os

INPUT_PATH = r"C://Users//geeth//OneDrive//Desktop//Projects//AQI//data//raw//aq_data.json"
OUTPUT_PATH = r"C://Users//geeth//OneDrive//Desktop//Projects//AQI//data//processed//clean.csv"


def preprocess():
    with open(INPUT_PATH, "r", encoding="utf-8") as f:
        raw_list = json.load(f)

    rows = []

    for data in raw_list:
        try:
            pollutants = data.get("iaqi", {})
            lat, lon = data["city"]["geo"]

            row = {
                "timestamp": data.get("timestamp"),
                "aqi": data.get("aqi"),
                "lat": lat,
                "lon": lon,
                "pm25": pollutants.get("pm25", {}).get("v"),
                "pm10": pollutants.get("pm10", {}).get("v"),
                "no2": pollutants.get("no2", {}).get("v"),
                "so2": pollutants.get("so2", {}).get("v"),
                "co": pollutants.get("co", {}).get("v"),
                "o3": pollutants.get("o3", {}).get("v"),
                "temp": pollutants.get("t", {}).get("v"),
                "humidity": pollutants.get("h", {}).get("v")
            }

            rows.append(row)

        except Exception as e:
            print("Skipping invalid record:", e)

    # Create DataFrame
    df = pd.DataFrame(rows)

    print("Before cleaning:")
    print(df.head())
    print("\nShape:", df.shape)

    # Convert timestamp
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    # Handle missing values properly
    df = df.fillna(df.mean(numeric_only=True))

    # Drop rows where AQI is missing (important)
    df = df.dropna(subset=["aqi"])

    # Remove duplicates
    df = df.drop_duplicates()

    # Save clean data
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print("\nAfter cleaning:")
    print(df.head())
    print("\nFinal Shape:", df.shape)
    print("\nClean dataset saved at:", OUTPUT_PATH)


if __name__ == "__main__":
    preprocess()