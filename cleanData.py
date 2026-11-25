import json
import sqlite3
from pathlib import Path
with open("trains.json", "r", encoding = "utf-8") as file:
    data = json.load(file)


# print(type(data))
# print(len(data))
# print(data[0])

train_rows = []

for train in data:
    train_number = train.get("trainNumber")
    train_type = train.get("trainType")
    commuter_line = train.get("commuterLine")
    cancelled = train.get("cancelled")

    if train_number is None:
        continue  # Skip this train if train_number is missing
   
    train_rows.append((train_number, train_type, commuter_line, cancelled))

print("valid train records:", len(train_rows))
#print(train_rows[:2])  # Print the first two rows to verify the data

connection = sqlite3.connect("trains.db")
cursor = connection.cursor()

try:
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS trains (
            train_number INTEGER PRIMARY KEY,
            train_type TEXT,
            commuter_line TEXT,
            cancelled BOOLEAN
        )
    ''')
    print("table created successfully.")

    cursor.executemany(""" 
        INSERT OR IGNORE INTO trains
        (train_number, train_type, commuter_line, cancelled)
        VALUES (?, ?, ?, ?) """, train_rows)

    connection.commit()
    print("data inserted successfully into the database.", cursor.rowcount)



    cursor.execute("SELECT COUNT(*) FROM trains")
    total = cursor.fetchone()[0]
    print("total records in the database:", total)

except sqlite3.Error as e:
    connection.rollback()
    print("database error:", e)

finally:
    connection.close()
    print("database connection closed.")

