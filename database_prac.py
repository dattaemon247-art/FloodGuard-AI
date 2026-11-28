import sqlite3
import os

connection = sqlite3.connect("floodguard.db")

cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    location TEXT NOT NULL,
    rainfall REAL,
    humidity REAL,
    river_water_level REAL
)
""")

connection.commit()


cursor.execute("""
INSERT INTO predictions
(location, rainfall, humidity, river_water_level)
VALUES (?, ?, ?, ?)
""", ("Rajshahi", 120, 85, 12.5))

connection.commit()


cursor.execute("SELECT * FROM predictions")

results = cursor.fetchall()

for row in results:
    print(row)


connection.close()

