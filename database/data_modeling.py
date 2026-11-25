import sqlite3

connection = sqlite3.connect("trains.db")
cursor = connection.cursor()


cursor.execute("PRAGMA foreign_keys = ON")

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS train_runs (
#     train_run_id INTEGER PRIMARY KEY,
#     train_number INTEGER NOT NULL,
#     departure_date TEXT NOT NULL,
#     train_type TEXT NOT NULL,
#     commuter_line TEXT,
#     cancelled INTEGER NOT NULL CHECK (cancelled IN (0, 1)),
#     UNIQUE(train_number, departure_date)
#     )
# """)

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS timetable_events (
#     event_id INTEGER PRIMARY KEY,
#     train_run_id INTEGER NOT NULL,
#     station_code TEXT NOT NULL,
#     event_type TEXT NOT NULL,
#     scheduled_time TEXT,
#     actual_time TEXT,

#     FOREIGN KEY (train_run_id)
#     REFERENCES train_runs(train_run_id)
# )
# """)

# connection.commit()

# print("Tables created successfully.")


# train = [
#     (1, 39, "2026-11-16", "IC", None, 0),
#     (2, 39, "2026-11-17", "IC", None, 0),
#     (3, 42, "2026-11-16", "S", "S", 1)
# ]

# cursor.executemany("""
# INSERT INTO train_runs(train_run_id, train_number, departure_date,
#  train_type, commuter_line, cancelled)
# VALUES (?, ?, ?, ?, ?, ?)
# """, train)

# events = [
#     (1, "HKI", "DEPARTURE",
#      "2026-11-16T08:00:00+02:00",
#      "2026-11-16T08:05:00+02:00"),

#     (1, "TPE", "ARRIVAL",
#      "2026-11-16T09:30:00+02:00",
#      "2026-11-16T09:35:00+02:00"),

#     (2, "HKI", "DEPARTURE",
#      "2026-11-17T10:00:00+02:00",
#      None),

#     (3, "HKI", "DEPARTURE",
#      "2026-11-16T12:00:00+02:00",
#      None)
# ]

# cursor.executemany("""
# INSERT INTO timetable_events
# (train_run_id, station_code, event_type,
#  scheduled_time, actual_time)
# VALUES (?, ?, ?, ?, ?)
# """, events)

# connection.commit()

# print("Timetable events inserted successfully!")


# connection.commit()
# cursor.execute("""
# SELECT
#     r.train_number,
#     r.departure_date,
#     r.train_type,
#     e.station_code,
#     e.event_type,
#     e.scheduled_time
# FROM train_runs AS r
# JOIN timetable_events AS e
#     ON r.train_run_id = e.train_run_id
# ORDER BY r.departure_date, e.scheduled_time
# """)

# results = cursor.fetchall()

# for row in results:
#     print(row)


# cursor.execute("""
# INSERT or IGNORE INTO train_runs(train_run_id, train_number, departure_date, train_type, commuter_line, cancelled)
# VALUES (4, 101, "2026-11-18", "P", "P", 0)
# """, )
# connection.commit()

# events = [
#     (4, "HKI", "DEPARTURE","2026-11-18T08:00:00+02:00", None),
#     (4, "TPE", "ARRIVAL", "2026-11-18T08:25:00+02:00", None)
# ]

# cursor.executemany("""
# INSERT INTO timetable_events(train_run_id, station_code, event_type, scheduled_time, actual_time)
# VALUES (?, ?, ?, ?, ?)
# """, events)
# connection.commit()
# # cursor.execute(""" SELECT * FROM train_runs WHERE train_run_id = 4""")
# # result = cursor.fetchone()
# # print(result)

# cursor.execute("""
# SELECT
#     r.train_number,
#     r.departure_date,
#     r.train_type,
#     e.station_code,
#     e.event_type,
#     e.scheduled_time
# FROM train_runs AS r
# JOIN timetable_events AS e
#     ON r.train_run_id = e.train_run_id
# ORDER BY r.departure_date, e.scheduled_time
# """)

# results = cursor.fetchall()

# for row in results:
#     print(row)

cursor.execute(""" SELECT COUNT(*) FROM train_runs""")
result = cursor.fetchone()
print(f"Total train runs: {result[0]}")

cursor.execute(""" SELECT COUNT(*) FROM timetable_events""")
result = cursor.fetchone()
print(f"Total timetable events: {result[0]}")

cursor.execute(""" SELECT  r.train_number, r.train_type, e.event_type
                    FROM train_runs AS r 
                JOIN timetable_events AS e
                ON r.train_run_id = e.train_run_id
            ORDER BY r.departure_date, e.scheduled_time""")

result = cursor.fetchall()
for trains in result:
    print(trains)


cursor.execute(""" SELECT e.train_run_id, r.train_number, COUNT(*)
FROM timetable_events as e
JOIN train_runs AS r
ON r.train_run_id = e.train_run_id
GROUP BY e.train_run_id"""
               )

result = cursor.fetchall()
for timetablesCount in result:
    print(timetablesCount)

connection.close