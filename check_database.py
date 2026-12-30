
import sqlite3

connection = sqlite3.connect("data/pulsecheck.db")

cursor = connection.cursor()

cursor.execute("SELECT * FROM checks")

results = cursor.fetchall()

for row in results:
    print(row)

connection.close()
