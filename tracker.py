import db

class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return f"{self.date} | {self.category} | {self.description} | Rs. {self.amount:.2f}"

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
        expenses = self.get_all_expenses()
        return sum(expense.amount for expense in expenses)

    def category_summary(self):
        return db.totals_by_category()

    def biggest_expense(self):
        expenses = self.get_all_expenses()

        if not expenses:
            return None

        return max(expenses, key=lambda expense: expense.amount)

    def search_expenses(self, keyword):
        expenses = self.get_all_expenses()

        return [
            expense for expense in expenses
            if keyword.lower() in expense.description.lower()
        ]

if __name__ == "__main__":
    tracker = ExpenseTracker()

    expense1 = Expense("2026-12-20", "Food", "Lunch", 150)
    expense2 = Expense("2026-12-20", "Transport", "Bus", 40)

    tracker.add_expense(expense1)
    tracker.add_expense(expense2)

    print("Total expenses:", len(tracker.expenses))

    for expense in tracker.expenses:
        print(expense)
    print("Total spent : Rs.", tracker.total_spent())
    print("Category summary:", tracker.category_summary())
    print("Biggest expense:", tracker.biggest_expense())
    print("Search results:")

    for expense in tracker.search_expenses("lunch"):
        print(expense)
