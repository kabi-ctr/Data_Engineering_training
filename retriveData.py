#retriving data from the database
import sqlite3

connection = sqlite3.connect("trains.db")
cursor = connection.cursor()

try:
    cursor.execute("SELECT Count(*) FROM trains")
    total= cursor.fetchone()[0]
    print("total records in the database:", total)

    cursor.execute("SELECT train_number, train_type from trains LIMIT 5")
    trains = cursor.fetchall()

    for train in trains:
        print(train)


    cursor.execute("SELECT train_number, train_type, cancelled from trains")
    trainsList = list(cursor.fetchall())

    for train in trainsList:
        print(train) 

except sqlite3.Error as e:
    print("database error:", e) 

finally:
    connection.close()
    print("database connection closed.")