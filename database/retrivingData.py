import sqlite3

connection = sqlite3.connect("trains.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")


cursor.execute(""" SELECT r.train_run_id, r.train_number, COUNT(*) AS timetable_count
FROM timetable_events as e
JOIN train_runs AS r ON r.train_run_id = e.train_run_id
GROUP BY e.train_run_id
HAVING timetable_count > 1
""")

result = cursor.fetchall()
for timetablesCount in result:
    print(timetablesCount)

connection.close()