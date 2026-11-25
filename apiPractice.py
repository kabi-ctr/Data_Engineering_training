import requests
import json
url = "https://rata.digitraffic.fi/api/v1/live-trains"


params = {
    "station": "HKI",
    "arrived_trains": 0,
    "departed_trains": 0,
    "arriving_trains": 0,
    "departing_trains": 10
}
response = requests.get(url, params=params)  
data = response.json()
print(response.status_code)
print(json.dumps(data, indent=4))
for train in data:
    print({
        "trainNumber": train["trainNumber"],
        "operator": train['operatorShortCode'],
        "cancelled": True if train['cancelled'] else False, 
        })