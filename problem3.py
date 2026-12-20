import csv
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("users.db")
cursor = connection.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

# Prevent duplicate email addresses
cursor.execute("""
CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email
ON users(email)
""")

# Read CSV file
with open("users.csv", "r", newline="", encoding="utf-8") as file:

    csv_reader = csv.DictReader(file)

    for row in csv_reader:

        name = row["name"]
        email = row["email"]

        cursor.execute("""
        INSERT OR IGNORE INTO users (name, email)
        VALUES (?, ?)
        """, (name, email))

connection.commit()

print("User data successfully inserted into SQLite!")

# Display stored records
cursor.execute("SELECT * FROM users")
records = cursor.fetchall()

print("\nUsers stored in database:")

for record in records:
    print(record)

connection.close()
     
