# AccuKnox Python Assignment

This repository contains Python programs demonstrating REST API integration, SQLite database operations, CSV processing, and data visualisation.

## Technologies Used
- Python 3
- SQLite
- Requests
- Matplotlib
- CSV
- JSON

## Assignment Problems

### Problem 1: API Data Retrieval and SQLite Storage
- Fetches book information from the Open Library Search API.
- Extracts book titles, authors, and publication years.
- Stores the information in a local SQLite database.
- Retrieves and displays stored records.

### Problem 2: Student Scores and Data Visualisation
- Fetches student scores from a locally hosted JSON API.
- Calculates the average student score.
- Generates a bar chart using Matplotlib.
- Displays the average score as a reference line.

Note: The API uses sample student data and runs locally.

### Problem 3: CSV Data to SQLite
- Reads user information from a CSV file.
- Inserts names and email addresses into SQLite.
- Retrieves and displays stored records.

## Project Files

| File | Description |
|---|---|
| problem1.py | Books API and SQLite |
| problem2.py | Student scores and bar chart |
| problem3.py | CSV to SQLite |
| students_api.py | Local student JSON API |
| users.csv | Sample user information |

## Installation

Install the required libraries:

```bash
pip install requests matplotlib
```

## How to Run

Run each program from the project directory:

```bash
python problem1.py
```

For Problem 2, first start the local API:

```bash
python students_api.py
```

Keep it running in one terminal. Open another terminal and execute:

```bash
python problem2.py
```

For Problem 3:

```bash
python problem3.py
```

## Learning Outcomes

- Working with REST APIs and JSON responses.
- Connecting Python applications to SQLite.
- Performing database CRUD operations.
- Reading and processing CSV files.
- Calculating averages and visualising data using Matplotlib.
