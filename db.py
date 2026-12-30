import sqlite3


DATABASE = "expenses.db"


def create_table():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL
            )
        """)


def add_expense(expense):
    with sqlite3.connect(DATABASE) as conn:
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
        return True


def get_all_expenses():
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.execute("""
            SELECT date, category, description, amount
            FROM expenses
            ORDER BY date, id
        """)
        return cursor.fetchall()


def get_expenses_by_month(month):
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.execute("""
            SELECT date, category, description, amount
            FROM expenses
            WHERE date LIKE ?
            ORDER BY date, id
        """, (month + "%",))
        return cursor.fetchall()


def totals_by_category(month=None):
    with sqlite3.connect(DATABASE) as conn:
        if month:
            cursor = conn.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
                ORDER BY category
            """, (month + "%",))
        else:
            cursor = conn.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                GROUP BY category
                ORDER BY category
            """)
        return dict(cursor.fetchall())


if __name__ == "__main__":
    create_table()
    print("Database table created successfully!")
