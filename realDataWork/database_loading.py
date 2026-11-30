import sqlite3
from cleanData import get_clean_train
import json
connection = sqlite3.connect("database/trains.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_key = ON")
# cursor.execute("PRAGMA table_info(train_runs)")
# columns=cursor.fetchall()   

# for column in columns:
#     print(column)
# cursor.execute("""
#     SELECT name
#     FROM sqlite_master
#     WHERE type = 'table';
# """)

# tables = cursor.fetchall()
# print(tables)

# # cursor.execute("PRAGMA index_list(train_runs)")

# cursor.execute("PRAGMA index_info(sqlite_autoindex_train_runs_1);")

# index = cursor.fetchall()
# print(index)

# cursor.execute("DROP TABLE timetable_events")
# connection.commit()


cursor.execute("""
CREATE TABLE IF NOT EXISTS timetable_events (
    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
    train_number INTEGER NOT NULL,
    departure_date TEXT NOT NULL,
    event_sequence INTEGER NOT NULL,
    station_short_code TEXT,
    event_type TEXT,
    scheduled_time TEXT,

    FOREIGN KEY (train_number, departure_date)
    REFERENCES train_runs (train_number, departure_date),

    UNIQUE (train_number, departure_date, event_sequence)
)
""")

connection.commit()


trains, rejection = get_clean_train()

train_rows = []

for train in trains:
    row = (train["train_number"],
           train["departure_date"],
           train["train_type"],
           train["commuter_line"],
           train["cancelled"]
    )
    train_rows.append(row)
#print(train_rows[1])
cursor.executemany("""
        INSERT OR IGNORE INTO train_runs
        (train_number, departure_date,train_type,commuter_line, cancelled)
        VALUES (?,?,?,?,?)""", train_rows)
connection.commit()

# cursor.execute("SELECT * FROM train_runs WHERE train_number =2")
# train1 = cursor.fetchall()
# print(train1)
# cursor.execute("PRAGMA table_info(timetable_events)")
# print(cursor.fetchall())


with open(
    "realDataWork/data/raw/train2026-11-18.json",
    "r",
    encoding="utf-8") as file:
    raw_trains = json.load(file)


valid_keys = {
    (train["train_number"], train["departure_date"])
    for train in trains
}
event_rows = []

for train in raw_trains:
    train_number = train.get('trainNumber')
    departure_date = train.get("departureDate")

    if (train_number, departure_date) in valid_keys:
        
        for sequence, event in enumerate(train.get("timeTableRows", []), start=1):
    
            station = event.get("stationShortCode")
            event_type = event.get("type")
            scheduled_time = event.get("scheduledTime")
            event_row = (
                train_number,
                departure_date,
                sequence,
                station,
                event_type,
                scheduled_time
            )
            event_rows.append(event_row)


cursor.executemany("""
    INSERT OR IGNORE INTO timetable_events
    (
        train_number,
        departure_date,
        event_sequence,
        station_short_code,
        event_type,
        scheduled_time
    )
    VALUES (?, ?, ?, ?, ?, ?)
""", event_rows)
connection.commit()
# cursor.execute("SELECT * FROM timetable_events WHERE train_number =2")
# train1 = cursor.fetchall()
# print(train1)
cursor.execute("""SELECT
    t.train_number,
    t.departure_date,
    t.train_type,
    e.station_short_code,
    e.event_type,
    e.scheduled_time

FROM train_runs AS t

JOIN timetable_events AS e

ON t.train_number = e.train_number
AND t.departure_date = e.departure_date

WHERE t.departure_date = '2026-11-18'

ORDER BY
    t.train_number,
    e.event_sequence

LIMIT 10;""")

data = cursor.fetchall()

for train in data:
    print(train)
connection.close()
