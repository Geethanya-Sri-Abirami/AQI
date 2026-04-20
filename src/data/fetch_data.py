import requests
import json
import os
import yaml
import time
from datetime import datetime

def load_api_key():
    with open(r"C://Users//geeth//OneDrive//Desktop//Projects//AQI//config//config.yaml", "r") as f:
        config = yaml.safe_load(f)
    return config["api_key"]


# Expanded locations (India)
locations = [
    (13.0827, 80.2707),  # Chennai
    (28.6139, 77.2090),  # Delhi
    (19.0760, 72.8777),  # Mumbai
    (12.9716, 77.5946),  # Bangalore
    (17.3850, 78.4867),  # Hyderabad
    (22.5726, 88.3639),  # Kolkata
    (26.9124, 75.7873),  # Jaipur
    (23.0225, 72.5714),  # Ahmedabad
    (18.5204, 73.8567),  # Pune
    (21.1702, 72.8311)   # Surat
]


def fetch_data():
    api_key = load_api_key()

    file_path = r"C://Users//geeth//OneDrive//Desktop//Projects//AQI//data//raw//aq_data.json"

    # Load existing data (append mode)
    if os.path.exists(file_path):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                existing_data = json.load(f)
        except:
            existing_data = []
    else:
        existing_data = []

    new_data = []

    for lat, lon in locations:
        url = f"https://api.waqi.info/feed/geo:{lat};{lon}/"

        try:
            response = requests.get(url, params={"token": api_key})
            data = response.json()

            if data["status"] == "ok":
                record = data["data"]

                # ✅ Add timestamp
                record["timestamp"] = datetime.now().isoformat()

                new_data.append(record)
                print(f"Fetched data for {lat}, {lon}")

            else:
                print(f"API error for {lat},{lon}: {data}")

            time.sleep(1)  # avoid rate limit

        except Exception as e:
            print("Error:", e)

    # ✅ Append new data
    existing_data.extend(new_data)

    # Save updated dataset
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(existing_data, f, indent=4)

    print(f"\nTotal records collected: {len(existing_data)}")


if __name__ == "__main__":
    fetch_data()