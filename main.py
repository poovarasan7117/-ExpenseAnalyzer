import argparse
from datetime import datetime
import math

import db
from storage import import_csv
from tracker import Expense, ExpenseTracker


def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_month(month):
    try:
        datetime.strptime(month, "%Y-%m")
        return True
    except ValueError:
        return False


def main():
    parser = argparse.ArgumentParser(
        description="ExpenseAnalyzer - Track your expenses"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new expense")
    add_parser.add_argument("--date", required=True)
    add_parser.add_argument("--category", required=True)
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--amount", type=float, required=True)

    summary_parser = subparsers.add_parser(
        "summary", help="View expense summary"
    )
    summary_parser.add_argument("--month", help="Filter by month (YYYY-MM)")

    subparsers.add_parser("list", help="View all expenses")

    import_parser = subparsers.add_parser(
        "import", help="Import expenses from a CSV file"
    )
    import_parser.add_argument(
        "path",
        nargs="?",
        default="data/expenses.csv",
        help="Path to the CSV file (default: data/expenses.csv)"
    )

    args = parser.parse_args()

    try:
        db.create_table()
        tracker = ExpenseTracker()

        if args.command == "add":
            if not validate_date(args.date):
                parser.error("Invalid date. Use YYYY-MM-DD format.")
            if not args.category.strip():
                parser.error("Category cannot be empty.")
            if not args.description.strip():
                parser.error("Description cannot be empty.")
            if not math.isfinite(args.amount) or args.amount <= 0:
                parser.error("Amount must be a finite number greater than zero.")

            expense = Expense(
                args.date,
                args.category.strip().title(),
                args.description.strip(),
                args.amount
            )

            if tracker.add_expense(expense):
                print("Expense added successfully!")
            else:
                print("This expense already exists. Skipped.")

        elif args.command == "list":
            expenses = tracker.get_all_expenses()
            if not expenses:
                print("No expenses found.")
            for expense in expenses:
                print(expense)

        elif args.command == "summary":
            if args.month and not validate_month(args.month):
                parser.error("Invalid month. Use YYYY-MM format.")

            category_totals = db.totals_by_category(args.month)
            total = sum(category_totals.values())

            print("Total expenses: Rs.", total)
            print("\nCategory-wise summary:")
            if not category_totals:
                print("No expenses found.")
            else:
                for category, amount in category_totals.items():
                    print(f"{category}: Rs. {amount:.2f}")

        elif args.command == "import":
            imported, skipped = import_csv(args.path)
            print(imported, "expenses imported successfully!")
            print(skipped, "duplicate expenses skipped.")

    except (OSError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
