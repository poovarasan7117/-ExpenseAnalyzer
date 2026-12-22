
from tracker import Expense, ExpenseTracker
from storage import load_expenses, save_expenses, export_report


def display_menu():
    print("\n========== ExpenseAnalyzer ==========")
    print("1. View All Expenses")
    print("2. View Total Expenses")
    print("3. Category-wise Summary")
    print("4. Biggest Expense")
    print("5. Search Expense")
    print("6. Add New Expense")
    print("7. Export Category Report")
    print("8. Exit")


if __name__ == "__main__":

    tracker = ExpenseTracker()

    try:
        expenses = load_expenses("data/expenses.csv")

        for expense in expenses:
            tracker.add_expense(expense)

    except (FileNotFoundError, ValueError) as error:
        print("Error loading expenses:", error)

    print("\nWelcome to ExpenseAnalyzer!")
    print("Total records loaded:", len(tracker.expenses))

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nAll Expenses:")

            print("{:<15} {:<15} {:<20} {:>10}".format(
                "Date", "Category", "Description", "Amount"
            ))

            print("-" * 65)

            for expense in tracker.expenses:
                print("{:<15} {:<15} {:<20} {:>10.2f}".format(
                    expense.date,
                    expense.category,
                    expense.description,
                    expense.amount
                ))

        elif choice == "2":
            print("\nTotal Expenses: Rs.", tracker.total_spent())

        elif choice == "3":
            print("\nCategory-wise Expenses:")

            summary = tracker.category_summary()

            for category, amount in summary.items():
                print(f"{category}: Rs. {amount:.2f}")

        elif choice == "4":
            biggest = tracker.biggest_expense()

            if biggest is None:
                print("No expenses available.")
            else:
                print("\nBiggest Expense:")
                print("Date:", biggest.date)
                print("Description:", biggest.description)
                print("Category:", biggest.category)
                print("Amount: Rs.", biggest.amount)

        elif choice == "5":
            keyword = input("Enter description to search: ")

            results = tracker.search_expenses(keyword)

            if results:
                print("\nSearch Results:")

                for expense in results:
                    print(expense)
            else:
                print("No matching expenses found.")

        elif choice == "6":
            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category: ")
            description = input("Enter description: ")

            try:
                amount = float(input("Enter amount: "))

                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue

                expense = Expense(
                    date,
                    category.strip().title(),
                    description.strip(),
                    amount
                )

                tracker.add_expense(expense)

                save_expenses("data/expenses.csv", tracker.expenses)

                print("Expense added and saved successfully!")

            except ValueError:
                print("Please enter a valid amount.")

        elif choice == "7":
            summary = tracker.category_summary()

            export_report("report.json", summary)

            print("Category report exported successfully!")

        elif choice == "8":
            print("Thank you for using ExpenseAnalyzer!")
            break

        else:
            print("Invalid choice. Please try again.")