import requests
import json
from pathlib import Path

depature_date = '2026-11-18'

apiURL = f"https://rata.digitraffic.fi/api/v1/trains/{depature_date}"
headers = {
    "Digitraffic-User": "TrainDataPractice/1.0"
}

try:    
    response = requests.get(apiURL, headers=headers,timeout=30)
    response.raise_for_status
    # print(response.status_code)
    # print('--------------response---------------')
    # print(type(response))
    # print(response.text[:200])
except requests.exceptions.RequestException as e:
    print("something went wrong",e)


rawFolder = Path("data/raw")
rawFolder.mkdir(parents= True, exist_ok=True)

rawfile = rawFolder/f"train{depature_date}.json"
rawfile.write_text(response.text,encoding='utf-8')


data = response.json()

# print(len(data))
# print(type(data))

if data:

    # print(data[0])
    print(data[0].keys())