
import sqlite3

# Connect to database
connection = sqlite3.connect("day7_notes.db")

cursor = connection.cursor()

# Create messages table
cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    message TEXT NOT NULL
)
""")

# Insert chat messages
cursor.execute(
    "INSERT INTO messages (username, message) VALUES (?, ?)",
    ("Kaviya", "Hello!"),
)

cursor.execute(
    "INSERT INTO messages (username, message) VALUES (?, ?)",
    ("Bot", "Welcome to Python Internship!")
)

connection.commit()

# Display messages
cursor.execute("SELECT * FROM messages")

print("Chat Messages:")

for message in cursor.fetchall():
    print(message)

connection.close()
