
import sqlite3

# Connect to database
connection = sqlite3.connect("day7_notes.db")

cursor = connection.cursor()

# 1. CREATE TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT UNIQUE,
    content TEXT
)
""")

print("Table created successfully!")

# 2. INSERT
cursor.execute(
    "INSERT OR IGNORE INTO notes (title, content) VALUES (?, ?)",
    ("Python", "Learning SQLite database")
)

connection.commit()
print("Data inserted successfully!")

# 3. SELECT
cursor.execute("SELECT * FROM notes")
records = cursor.fetchall()

print("\nAll Notes:")
for record in records:
    print(record)

# 4. UPDATE
cursor.execute(
    "UPDATE notes SET content = ? WHERE title = ?",
    ("Learning FastAPI and SQLite", "Python")
)

connection.commit()
print("\nData updated successfully!")

# 5. DELETE
cursor.execute(
    "DELETE FROM notes WHERE title = ?",
    ("Python",)
)

connection.commit()
print("Data deleted successfully!")

connection.close()
