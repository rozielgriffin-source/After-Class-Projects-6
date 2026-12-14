import sqlite3
import pandas as pd

conn = sqlite3.connect(':memory:')

conn.execute("""CREATE TABLE destination (
    destination_id   INTEGER PRIMARY KEY,
    destination_name TEXT NOT NULL UNIQUE,
    country          TEXT NOT NULL
)""")

conn.execute("""CREATE TABLE attraction (
    attraction_id   INTEGER PRIMARY KEY,
    attraction_name TEXT NOT NULL,
    destination_id  INTEGER
)""")

conn.executemany("INSERT INTO destination VALUES (?, ?, ?)", [
    (1, 'Paris', 'France'),
    (2, 'Tokyo', 'Japan'),
    (3, 'Sydney', 'Australia'),
    (4, 'Rome', 'Italy'),
    (5, 'Cairo', 'Egypt'),
    (6, 'Dubai', 'UAE'),
])

conn.executemany("INSERT INTO attraction VALUES (?, ?, ?)", [
    (1, 'Eiffel Tower', 1),
    (2, 'Louvre Museum', 1),
    (3, 'Tokyo Tower', 2),
    (4, 'Senso-ji Temple', 2),
    (5, 'Sydney Opera House', 3),
    (6, 'Colosseum', 4),
    (7, 'Trevi Fountain', 4),
])
conn.commit()

destinations = pd.read_sql("SELECT * FROM destination", conn)
attractions = pd.read_sql("SELECT * FROM attraction", conn)

print("Destination table:")
print(destinations)
print()

print("Attraction table:")
print(attractions)
print()
query = """SELECT destination.destination_name, destination.country, attraction.attraction_name FROM destination INNER JOIN attraction ON destination.destination_id = attraction.destination_id"""
inner = pd.read_sql(query,conn)
print("INNER JOIN - destinations matched with their attractions:")
print(inner)
print()

query = """SELECT destination.destination_name, destination.country, attraction.attraction_name FROM destination LEFT JOIN attraction ON destination.destination_id = attraction.destination_id"""
left = pd.read_sql(query, conn)

print("LEFT JOIN - all destinations, NULL where no attraction is found:")
print(left)
print()

query = """SELECT destination.destination_name, attraction.attraction_name FROM destination CROSS JOIN attraction WHERE destination.destination_id <= 2"""
cross = pd.read_sql(query, conn)
print("CROSS JOIN - first 2 destinations paired with every attraction:")
print(cross)
print()

query = """SELECT destination_name AS name, 'Destination' AS type FROM destination UNION SELECT attraction_name AS name, 'Attraction' AS type FROM attraction"""
union = pd.read_sql(query, conn)
print("UNION - all destination names and attraction names combined:")
print(union)

conn.close()