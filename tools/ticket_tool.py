import sqlite3
from pathlib import Path


DATABASE_PATH = (
    Path(__file__).resolve().parent.parent
    / "database"
    / "support.db"
)


def create_ticket(customer_query, category, resolution):

    if not customer_query or not customer_query.strip():
        raise ValueError("Customer query cannot be empty.")

    if not category or not category.strip():
        raise ValueError("Ticket category cannot be empty.")

    if not resolution or not resolution.strip():
        raise ValueError("Resolution cannot be empty.")

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    try:

        with connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS tickets (
                    ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_query TEXT,
                    category TEXT,
                    resolution TEXT,
                    status TEXT
                )
            """)

            cursor = connection.execute("""
                INSERT INTO tickets
                (customer_query, category, resolution, status)
                VALUES (?, ?, ?, ?)
            """, (
                customer_query.strip(),
                category.strip(),
                resolution.strip(),
                "Open"
            ))

            ticket_id = cursor.lastrowid

    finally:
        connection.close()

    return f"Support ticket #{ticket_id} created successfully!"