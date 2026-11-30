import json
from pathlib import Path

file = Path('realDataWork/data/raw/train2026-11-18.json')

with file.open('r',encoding= "utf-8") as file:
    trains = json.load(file)


# print(type(trains))
# print(len(trains))

# print(trains[0].keys())
# print(trains[0].get('timeTableRows'),[])

cleaned_trains = list()

for train in trains:

    train_number = train.get("trainNumber")
    departure_date = train.get("departureDate")
    train_type = train.get("trainType")
    train_category = train.get("trainCategory")
    commuterLine = train.get('commuterLinerID')
    cancelled = train.get('cancelled')

    timeschedule = train.get('timeTableRows')
    timetable_row_count = len(timeschedule)
    first_station = timeschedule[0].get('stationShortCode')
    last_station = timeschedule[len(timeschedule)-1].get("stationShortCode")

    cleantrain = {"train_number":train_number, "departure_date":departure_date, "train_type":train_type,"train_category":train_category, "commuterLine":commuterLine, "cancelled":cancelled, "first_station":first_station,"last_station":last_station}

    cleaned_trains.append(cleantrain)


#print(type(trains[0].get('timeTableRows')))

# rows = trains[0].get('timeTableRows')

# print("------------------timetable keys-----------------")
# print(rows[0].keys())
# #print(rows[:100])

# print(len(cleaned_trains))
# print(cleaned_trains[:20])