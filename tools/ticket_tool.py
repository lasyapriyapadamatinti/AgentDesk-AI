import sqlite3


def create_ticket(customer_query, category, resolution):

    connection = sqlite3.connect("database/support.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_query TEXT,
            category TEXT,
            resolution TEXT,
            status TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO tickets
        (customer_query, category, resolution, status)
        VALUES (?, ?, ?, ?)
    """, (customer_query, category, resolution, "Open"))

    connection.commit()

    ticket_id = cursor.lastrowid

    connection.close()

    return f"Support ticket #{ticket_id} created successfully!"