import csv
import json
from tracker import Expense, ExpenseTracker
from datetime import datetime


def load_expenses(path):
    expenses = []

    with open(path, "r", newline="") as file:
        reader = csv.DictReader(file)

        required_columns = {"date", "category", "description", "amount"}

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("CSV file has missing or incorrect columns.")


        for row in reader:
            try:
                date = row["date"].strip()
                category = row["category"].strip().title()
                description = row["description"].strip()
                amount = float(row["amount"])

                datetime.strptime(date, "%Y-%m-%d")

                if not category or not description:
                    raise ValueError("Category or description is empty.")

                if amount <= 0:
                    raise ValueError("Amount must be greater than zero.")

                expense = Expense(
                    date,
                    category,
                    description,
                    amount
                )

                expenses.append(expense)

            except (ValueError, TypeError, AttributeError) as error:
                raise ValueError(
                    f"Invalid expense record: {row}. Error: {error}"
                )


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
