import sqlite3

connection = sqlite3.connect("trains.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

new_trains = [
    (39, "2026-11-16", "IC", None, 0),
    (55, "2026-11-19", "IC", None, 0),
    (62, "2026-11-19", "S", "S", 0)
]

cursor.executemany(""" INSERT OR IGNORE INTO train_runs(train_number, departure_date, train_type, commuter_line, cancelled)
VALUES (?, ?, ?, ?, ?) """, new_trains)

connection.commit()
print(cursor.rowcount, "new train runs inserted successfully.")


cursor.execute(""" SELECT train_number, departure_date, train_type
                FROM train_runs
                where departure_date = "2026-11-19"
                ORDER BY train_number
                """)

trains = cursor.fetchall()

for train in trains:
    print(train)

connection.close()