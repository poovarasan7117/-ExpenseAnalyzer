import csv
import json
from tracker import Expense, ExpenseTracker


def load_expenses(path):
    expenses = []

    with open(path, "r", newline="") as file:
        reader = csv.DictReader(file)

        required_columns = {"date", "category", "description", "amount"}

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("CSV file has missing or incorrect columns.")

        for row in reader:
            row["date"] = row["date"].strip()
            row["category"] = row["category"].strip().title()
            row["description"] = row["description"].strip()
            row["amount"] = float(row["amount"])

            expense = Expense(
                row["date"],
                row["category"],
                row["description"],
                row["amount"]
            )

            expenses.append(expense)

    return expenses


def save_expenses(path, expenses):
    fieldnames = ["date", "category", "description", "amount"]

    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for expense in expenses:
            writer.writerow({
                "date": expense.date,
                "category": expense.category,
                "description": expense.description,
                "amount": expense.amount
            })

def export_report(path, summary):
    with open(path, "w") as file:
        json.dump(summary, file, indent=4)  