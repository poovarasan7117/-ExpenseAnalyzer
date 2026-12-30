import csv
import json
import math
from datetime import datetime

import db
from tracker import Expense


def load_expenses(path):
    expenses = []
    required_columns = {"date", "category", "description", "amount"}

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not required_columns.issubset(set(reader.fieldnames or [])):
            raise ValueError(
                "CSV file has missing or incorrect columns. "
                "Required columns: date, category, description, amount."
            )

        for row_number, row in enumerate(reader, start=2):
            try:
                date = (row.get("date") or "").strip()
                category = (row.get("category") or "").strip().title()
                description = (row.get("description") or "").strip()
                amount = float(row.get("amount", ""))

                datetime.strptime(date, "%Y-%m-%d")

                if not category:
                    raise ValueError("Category cannot be empty.")
                if not description:
                    raise ValueError("Description cannot be empty.")
                if not math.isfinite(amount) or amount <= 0:
                    raise ValueError(
                        "Amount must be a finite number greater than zero."
                    )

                expenses.append(
                    Expense(date, category, description, amount)
                )

            except (ValueError, TypeError, AttributeError) as error:
                raise ValueError(
                    f"Invalid expense on CSV row {row_number}: {error}"
                ) from error

    return expenses


def import_csv(path):
    """Load cleaned CSV expenses into SQLite and return (imported, skipped)."""
    expenses = load_expenses(path)
    imported = 0
    skipped = 0

    for expense in expenses:
        if db.add_expense(expense):
            imported += 1
        else:
            skipped += 1

    return imported, skipped


def save_expenses(path, expenses):
    fieldnames = ["date", "category", "description", "amount"]
    with open(path, "w", newline="", encoding="utf-8") as file:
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
    with open(path, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)
