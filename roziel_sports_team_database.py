import sqlite3
import pandas as pd
 
conn = sqlite3.connect('sports_team.db')
conn.execute("DROP TABLE IF EXISTS Player;")

conn.execute("""
CREATE TABLE Player (
    Player_Id INTEGER PRIMARY KEY,
    Player_Name TEXT NOT NULL UNIQUE,
    Team_Name TEXT NOT NULL,
    Jersey_Number INTEGER,
    Is_Captain TEXT DEFAULT 'No'
);
""")
conn.commit()
print("Table created successfully!")

conn.execute("INSERT INTO Player VALUES (1, 'Jeramiah', 'Tigers', 6);")
conn.execute("INSERT INTO Player VALUES (2, 'Roziel', 'Jaguars', 4, 'Yes');")
conn.execute("INSERT INTO Player VALUES (3, 'Stephanie', 'Jaguars', 44, 'Yes');")
conn.execute("INSERT INTO Player VALUES (4, 'Caleb', 'Lions', 34, 'No');")
conn.execute("INSERT INTO Player VALUES (5, 'Penelope', 'Eagles', 11, 'No');")
conn.execute("INSERT INTO Player (Player_Id, Player_Name, Team_Name) VALUES (6, 'Ben', 'Eagles');")
conn.commit()
print("Rows inserted successfully!")
 
players = pd.read_sql("SELECT * FROM Player;", conn)
print(players)

print("\n--- Testing PRIMARY KEY ---")
try:
    conn.execute("INSERT INTO Player VALUES (1, 'Sandy', 'Sharks', 8, 'No');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("Player_Id 1 already belongs to Jeramiah — PRIMARY KEY must be unique.")

print("\n--- Testing NOT NULL ---")
try:
    conn.execute("INSERT INTO Player VALUES (7, 'Bella', NULL, 6, 'No');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("Team_Name is NOT NULL — every player must have a team name.")
 
print("\n--- Testing UNIQUE ---")
try:
    conn.execute("INSERT INTO Player VALUES (8, 'Roziel', 'Sharks', 12, 'No');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("Player_Name is UNIQUE — 'Roziel' is already in the table.")

print("\n--- DEFAULT value check for Ben ---")
ben = pd.read_sql("""SELECT Player_Name, Team_Name, Is_Captain
    FROM Player
    WHERE Player_Name == 'Ben';""", conn)
 
print(ben)
print("Is_Captain was not given — DEFAULT 'No' was used automatically.")

print("\n--- NULL in the Jersey_Number column ---")
all_players = pd.read_sql("""SELECT Player_Name, Team_Name, Jersey_Number
    FROM Player;""", conn)
 
print(all_players)
 
missing = pd.read_sql("""SELECT Player_Name FROM Player
    WHERE Jersey_Number IS NULL;""", conn)
 
print("Players with no jersey number:")
print(missing)
 
has_data = pd.read_sql("""SELECT Player_Name, Jersey_Number FROM Player
    WHERE Jersey_Number IS NOT NULL;""", conn)
 
print("Players with jersey numbers:")
print(has_data)
 
conn.close()