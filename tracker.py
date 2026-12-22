class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return f"{self.date} | {self.category} | {self.description} | Rs. {self.amount:.2f}"

class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)
    
    def total_spent(self):
        total = 0
        for expense in self.expenses:
            total += expense.amount
        return total
    
    def category_summary(self):
        summary = {}

        for expense in self.expenses:
            category = expense.category

            if category in summary:
                summary[category] += expense.amount
            else:
                summary[category] = expense.amount

        return summary
    def biggest_expense(self):
        if not self.expenses:
            return None
 
        biggest = self.expenses[0]

        for expense in self.expenses:
            if expense.amount > biggest.amount:
                biggest = expense

        return biggest
    def search_expenses(self, keyword):
        results = []

        for expense in self.expenses:
            if keyword.lower() in expense.description.lower():
                results.append(expense)

        return results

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
