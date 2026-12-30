import db


class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return (
            f"{self.date} | {self.category} | {self.description} "
            f"| Rs. {self.amount:.2f}"
        )


class ExpenseTracker:
    def add_expense(self, expense):
        return db.add_expense(expense)

    def get_all_expenses(self):
        rows = db.get_all_expenses()
        return [
            Expense(date, category, description, amount)
            for date, category, description, amount in rows
        ]

    def total_spent(self):
        return sum(expense.amount for expense in self.get_all_expenses())

    def category_summary(self):
        return db.totals_by_category()

    def biggest_expense(self):
        expenses = self.get_all_expenses()
        if not expenses:
            return None
        return max(expenses, key=lambda expense: expense.amount)

    def search_expenses(self, keyword):
        return [
            expense for expense in self.get_all_expenses()
            if keyword.lower() in expense.description.lower()
        ]
