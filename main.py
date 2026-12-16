import csv
def load_expenses(path):
    expenses = []
    try:
        with open(path, "r", newline="") as file:
            reader = csv.DictReader(file)
            required_columns = {"date", "category", "description", "amount"}
            if not required_columns.issubset(reader.fieldnames or []):
                raise ValueError("CSV file has missing or incorrect columns.")
            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)
        if not expenses:
            raise ValueError("No expense records found.")
        return expenses
    except FileNotFoundError:
        print("Error: CSV file not found.")
        return []
    except ValueError as error:
        print("Error:", error)
        return []
def total_spent(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total
def category_summary(expenses):
    summary = {}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount
    return summary
def biggest_expense(expenses):
    biggest = expenses[0]
    for expense in expenses:
        if expense["amount"] > biggest["amount"]:
            biggest = expense
    return biggest
def display_menu():
    print("\n========== ExpenseAnalyzer ==========")
    print("1. View All Expenses")
    print("2. View Total Expenses")
    print("3. Category-wise Summary")
    print("4. Biggest Expense")
    print("5. Exit")
if __name__ == "__main__":
    expenses = load_expenses("data/expenses.csv")
    print("Welcome to ExpenseAnalyzer!")
    print("Total records loaded:", len(expenses))
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if not expenses and choice in ["1", "2", "3", "4"]:
            print("No expenses available. Please check your CSV file.")
            continue
        if choice == "1":
            print("\nAll Expenses:")
            print("{:<15} {:<15} {:<20} {:>10}".format(
                "Date", "Category", "Description", "Amount"
            ))
            print("-" * 65)
            for expense in expenses:
                print("{:<15} {:<15} {:<20} {:>10.2f}".format(
                    expense["date"],
                    expense["category"],
                    expense["description"],
                    expense["amount"]
                ))
        elif choice == "2":
            print("\nTotal Expenses: Rs.", total_spent(expenses))
        elif choice == "3":
            print("\nCategory-wise Expenses:")
            summary = category_summary(expenses)
            for category, amount in summary.items():
                print(f"{category}: Rs. {amount:.2f}")
        elif choice == "4":
            biggest = biggest_expense(expenses)
            print("\nBiggest Expense:")
            print("Date:", biggest["date"])
            print("Description:", biggest["description"])
            print("Category:", biggest["category"])
            print("Amount: Rs.", biggest["amount"])
        elif choice == "5":
            print("Thank you for using ExpenseAnalyzer!")
            break
        else:
            print("Invalid choice. Please try again.")