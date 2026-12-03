import sqlite3

# Connect to the database
conn = sqlite3.connect("data/drone_security.db")
cursor = conn.cursor()

# Check available tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()

print("Database tables:")
for table in tables:
    print(table[0])

# Check indexed records
cursor.execute("SELECT COUNT(*) FROM frames")
total = cursor.fetchone()[0]

print("\nTotal indexed records:", total)

conn.close()