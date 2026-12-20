
import sqlite3
from pathlib import Path

# Database file location
DB_PATH = Path(__file__).resolve().parent / "finance.db"


def get_connection():
    """Create a connection to the SQLite database."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create transactions table if it does not exist."""

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_type TEXT NOT NULL
                CHECK(transaction_type IN ('Income', 'Expense')),
            amount REAL NOT NULL CHECK(amount > 0),
            category TEXT NOT NULL,
            description TEXT,
            transaction_date TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def add_transaction(transaction_type, amount, category,
                    description, transaction_date):
    """Save a new income or expense transaction."""

    if transaction_type not in ("Income", "Expense"):
        raise ValueError("Invalid transaction type.")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    connection = get_connection()

    connection.execute("""
        INSERT INTO transactions
        (transaction_type, amount, category, description, transaction_date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        transaction_type,
        amount,
        category,
        description,
        transaction_date
    ))

    connection.commit()
    connection.close()


def get_all_transactions():
    """Fetch all transactions."""

    connection = get_connection()

    cursor = connection.execute("""
        SELECT * FROM transactions
        ORDER BY transaction_date DESC, id DESC
    """)

    transactions = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return transactions


def delete_transaction(transaction_id):
    """Delete a transaction using its ID."""

    connection = get_connection()

    connection.execute(
        "DELETE FROM transactions WHERE id = ?",
        (transaction_id,)
    )

    connection.commit()
    connection.close()


# Initialize database
if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully!")
