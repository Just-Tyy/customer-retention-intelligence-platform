import sqlite3
from pathlib import Path

DB_PATH = Path("database/telecom.db")
SCHEMA_PATH = Path("database/schema.sql")

conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

with open(SCHEMA_PATH, "r") as f:
    schema = f.read()

cursor.executescript(schema)

conn.commit()

conn.close()

print("Table created successfully!")