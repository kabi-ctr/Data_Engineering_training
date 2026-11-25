import sqlite3

connection = sqlite3.connect('trains.db')
cursor = connection.cursor()

cursor.execute ("""
CREATE TABLE IF NOT EXISTS trains (
    train_number INTEGER PRIMARY KEY,
    train_type TEXT,
    commuter_line TEXT,
    cancelled BOOLEAN
    
    )
                """)

connection.commit()

trains = [
    (39, 'IC', '', False),
    (101, 'P', 'P', True),
    (42, 'S', '', False)
]

cursor.executemany("""
INSERT INTO trains (
train_number, train_type, commuter_line, cancelled) 
VALUES (?, ?, ?, ?)
""", trains)

connection.commit()

print("------All trains-----")

cursor.execute("SELECT * FROM trains")
all_trains = cursor.fetchall()

for trains in all_trains:
    print(trains)

cursor.execute("SELECT * FROM trains WHERE cancelled = 1")
cancelled_trains = cursor.fetchall()

print("------Cancelled trains-----")
for trains in cancelled_trains:
    print(trains)

cursor.execute("SELECT COUNT(*) FROM trains")
train_count = cursor.fetchone()[0]  
print("Total number of trains:", train_count)


cursor.execute("SELECT * FROM trains WHERE cancelled = 0")
non_cancelled_trains = cursor.fetchall()

print("------Non-cancelled trains-----")
for trains in non_cancelled_trains:
    print(trains)

cursor.execute("SELECT * FROM trains ORDER BY train_number DESC")
descending_trains = cursor.fetchall()
print("------Trains in descending order-----")
for trains in descending_trains:
    print(trains)

cursor.execute("SELECT train_type, COUNT(*) FROM trains GROUP BY train_type")
type_counts = cursor.fetchall()
print("------Train types and their counts-----")
for count in type_counts:
    print(count)

connection.close()