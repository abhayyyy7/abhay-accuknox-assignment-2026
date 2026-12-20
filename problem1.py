import requests
import sqlite3

# STEP 1: Fetch data from API
API_URL = "https://openlibrary.org/search.json?q=python&limit=10"

response = requests.get(API_URL)

if response.status_code == 200:

    data = response.json()
    books = data["docs"]

    print("Books fetched successfully!")

    # STEP 2: Display books
    for book in books:
        title = book.get("title", "Unknown")
        authors = book.get("author_name", ["Unknown"])
        year = book.get("first_publish_year", "Unknown")

        print("Title:", title)
        print("Author:", ", ".join(authors))
        print("Publication Year:", year)
        print("-" * 40)

    # STEP 3: DATABASE CODE GOES HERE

    connection = sqlite3.connect("books.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        publication_year INTEGER
    )
    """)

    for book in books:
        title = book.get("title", "Unknown")
        authors = book.get("author_name", ["Unknown"])
        author = ", ".join(authors)
        year = book.get("first_publish_year")

        cursor.execute("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
        """, (title, author, year))

    connection.commit()

    print("\nBooks successfully stored in SQLite database!")

    # STEP 4: Retrieve records
    cursor.execute("SELECT * FROM books")

    records = cursor.fetchall()

    for record in records:
        print(record)

    connection.close()

else:
    print("API request failed:", response.status_code)