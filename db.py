
import sqlite3


def create_table():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_expense(expense):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id FROM expenses
        WHERE date = ?
        AND category = ?
        AND description = ?
        AND amount = ?
    """, (
        expense.date,
        expense.category,
        expense.description,
        expense.amount
    ))

    if cursor.fetchone():
        conn.close()
        return False

    cursor.execute("""
        INSERT INTO expenses (date, category, description, amount)
        VALUES (?, ?, ?, ?)
    """, (
        expense.date,
        expense.category,
        expense.description,
        expense.amount
    ))

    conn.commit()
    conn.close()

    return True


def get_all_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT date, category, description, amount
        FROM expenses
        ORDER BY date
    """)

    rows = cursor.fetchall()
    conn.close()

    return rows


def get_expenses_by_month(month):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT date, category, description, amount
        FROM expenses
        WHERE date LIKE ?
        ORDER BY date
    """, (month + "%",))

    rows = cursor.fetchall()
    conn.close()

    return rows


def totals_by_category():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
    """)

    results = cursor.fetchall()
    conn.close()

    return dict(results)


if __name__ == "__main__":
    create_table()
    print("Database table created successfully!")
