
import argparse
from datetime import datetime
from tracker import Expense, ExpenseTracker
from storage import load_expenses
import db


def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def main():
    parser = argparse.ArgumentParser(
        description="ExpenseAnalyzer - Track your expenses"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add command
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new expense"
    )

    add_parser.add_argument("--date", required=True)
    add_parser.add_argument("--category", required=True)
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--amount", type=float, required=True)

    # Summary command
    summary_parser = subparsers.add_parser(
        "summary",
        help="View expense summary"
    )

    summary_parser.add_argument("--month")

    # List command
    subparsers.add_parser(
        "list",
        help="View all expenses"
    )

    # Import command
    import_parser = subparsers.add_parser(
        "import",
        help="Import expenses from CSV"
    )

    import_parser.add_argument(
        "path",
        nargs="?",
        default="data/expenses.csv",
        help="Path to the CSV file"
    )

    args = parser.parse_args()

    db.create_table()
    tracker = ExpenseTracker()

    # Add expense
    if args.command == "add":

        if args.amount <= 0:
            parser.error("Amount must be greater than zero.")

        if not validate_date(args.date):
            parser.error("Invalid date. Use YYYY-MM-DD format.")

        if not args.category.strip():
            parser.error("Category cannot be empty.")

        if not args.description.strip():
            parser.error("Description cannot be empty.")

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

    # List expenses
    elif args.command == "list":

        expenses = tracker.get_all_expenses()

        if not expenses:
            print("No expenses found.")

        for expense in expenses:
            print(expense)

    # Summary

    elif args.command == "summary":

        if args.month:
            try:
                datetime.strptime(args.month, "%Y-%m")
            except ValueError:
                parser.error("Invalid month. Use YYYY-MM format.")

            rows = db.get_expenses_by_month(args.month)
            expenses = [
                Expense(date, category, description, amount)
                for date, category, description, amount in rows
            ]

        else:
            expenses = tracker.get_all_expenses()

        total = sum(expense.amount for expense in expenses)

        print("Total expenses: Rs.", total)

        summary = {}

        for expense in expenses:
            summary[expense.category] = (
                summary.get(expense.category, 0)
                + expense.amount
            )

        print("\nCategory-wise summary:")

        for category, amount in summary.items():
            print(f"{category}: Rs. {amount:.2f}")


    # Import CSV
    elif args.command == "import":

        try:
            expenses = load_expenses(args.path)

            imported = 0
            skipped = 0

            for expense in expenses:
                if tracker.add_expense(expense):
                    imported += 1
                else:
                    skipped += 1

            print(imported, "expenses imported successfully!")
            print(skipped, "duplicate expenses skipped.")

        except (FileNotFoundError, ValueError) as error:
            print("Import error:", error)


if __name__ == "__main__":
    main()
