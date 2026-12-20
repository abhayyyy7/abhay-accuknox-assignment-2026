import requests
import sqlite3

API_URL = "https://openlibrary.org/search.json?q=python&limit=10"

try:
    # Fetch books from API
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    data = response.json()
    books = data.get("docs", [])

    print("Books fetched successfully!")

    # Connect to SQLite
    connection = sqlite3.connect("books.db")
    cursor = connection.cursor()

    # Create books table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        publication_year INTEGER
    )
    """)

    # Prevent duplicate books
    cursor.execute("""
    CREATE UNIQUE INDEX IF NOT EXISTS idx_unique_books
    ON books(title, author, publication_year)
    """)

    # Insert books
    for book in books:
        title = book.get("title", "Unknown")
        authors = book.get("author_name", ["Unknown"])
        author = ", ".join(authors)
        year = book.get("first_publish_year")

        cursor.execute("""
        INSERT OR IGNORE INTO books
        (title, author, publication_year)
        VALUES (?, ?, ?)
        """, (title, author, year))

    connection.commit()

    # Display stored books
    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()

    print("\nBooks stored in database:")

    for record in records:
        print(record)

    connection.close()

except requests.exceptions.RequestException as error:
    print("API error:", error)

except sqlite3.Error as error:
    print("Database error:", error)

except (ValueError, KeyError) as error:
    print("Data processing error:", error)
