import os
import sqlite3
from pathlib import Path


db_path = Path(os.getenv("DB_PATH", "/data/trains.db"))

if not db_path.is_file():
    raise SystemExit(f"Database not found: {db_path}")

connection = sqlite3.connect(
    f"file:{db_path}?mode=ro",
    uri=True
)

try:
    train_count = connection.execute("""
        SELECT COUNT(*)
        FROM train_runs
    """).fetchone()[0]

    event_count = connection.execute("""
        SELECT COUNT(*)
        FROM timetable_events
    """).fetchone()[0]

    orphan_count = connection.execute("""
        SELECT COUNT(*)
        FROM timetable_events AS e

        LEFT JOIN train_runs AS t

        ON e.train_number = t.train_number
        AND e.departure_date = t.departure_date

        WHERE t.train_number IS NULL
    """).fetchone()[0]

finally:
    connection.close()


print("------ Railway Data Quality Report ------")

print("Train records:", train_count)
print("Timetable events:", event_count)
print("Orphan events:", orphan_count)

if orphan_count == 0:
    print("STATUS: PASS")
else:
    print("STATUS: FAIL")
    raise SystemExit(1)