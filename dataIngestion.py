import requests
import json
from datetime import datetime, timezone
from pathlib import Path

url = "https://rata.digitraffic.fi/api/v1/live-trains"

params = {
    "station": "HKI",
    "arrived_trains": 0,
    "departed_trains": 0,
    "arriving_trains": 0,
    "departing_trains": 10
}

def get_train_data():
    print("starting train data ingestion....")

    try:

        print("connecting to the API...")
        response = requests.get(url, params=params, timeout=30)

        response.raise_for_status()
        print("API Status:", response.status_code)
        data = response.json()
        if not data:
            print("No data received from the API.")
            return None
        print("data collected successfully from the API.", len(data))
        return data
    
    except requests.exceptions.RequestException as e:
        print("error:", e)
        return None


def save_train_data(data):
    
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    date_folder = datetime.now(timezone.utc).strftime("%Y%m%d")
    
    folder = Path("data/raw/digitraffic")/f"ingestion_date={date_folder}"
    folder.mkdir(parents=True, exist_ok=True)

    filepath= folder/f"train_{timestamp}.json"
    print("saving train data to file...")
    try:
        with open(filepath,'w', encoding='utf-8') as file:
            json.dump(data, file, indent = 4, ensure_ascii=False)
        print("train data saved successfully to file.")
        return True
    except OSError as e:
        print("error saving data:", e)
        return False

data = get_train_data()

saved = False
if data is not None:
    saved = save_train_data(data)

    if saved:
        print("train data ingestion completed successfully!")
else:
    print("train data ingestion failed due to API error or no data received.")

print("-----Ingestion summary----- ")

print({
        "Source": "DigiTraffic API",
        "station": "HKI",
        "Total trains collected": len(data) if data is not None else 0, 
        "status": "success" if saved else "failed",
        })