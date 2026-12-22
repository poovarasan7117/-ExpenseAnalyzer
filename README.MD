# ExpenseAnalyzer

## About the Project
ExpenseAnalyzer is a Python-based application that helps users record, manage, search, and analyse their daily expenses using CSV and JSON files.

## Features
- Load expenses from a CSV file.
- View all expense records.
- Calculate total expenses.
- Display category-wise expense summaries.
- Identify the biggest expense.
- Add new expense records.
- Save expenses to a CSV file.
- Search expenses by description (case-insensitive).
- Export category-wise summaries to a JSON file.
- Handle invalid expense amounts.
- Interactive menu-driven interface.

## Technologies Used
- Python
- CSV module
- JSON module
- Object-Oriented Programming (OOP)

## Project Structure

```text
ExpenseAnalyzer/
│
├── data/
│   ├── expenses.csv
│   └── test_expenses.csv
│
├── main.py
├── tracker.py
├── storage.py
├── report.json
├── README.md
└── .gitignore
```

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

5. Select an option from the menu.

## Sample Results

- Original records: 18
- Total expenses before adding a new record: Rs. 4310
- New expense added: Evening snacks
- New expense amount: Rs. 50
- Updated total expenses: Rs. 4360
- Biggest expense: Headphones
- Biggest expense amount: Rs. 1200

## Python Concepts Practised
- Classes and Objects
- Constructors (`__init__`)
- Special methods (`__str__`)
- Methods and Functions
- Modules and Imports
- Lists and Dictionaries
- CSV File Handling
- JSON File Handling
- Exception Handling
- Case-insensitive Searching

## Author
Poovarasan R

## Internship Project
SkillMe - Python Engineering Internship

## Project Progress
- Week 1: CSV Reader and Expense Summariser – Completed.
- Week 2: Classes, Modules and Clean Data – Completed.