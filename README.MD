# ExpenseAnalyzer

ExpenseAnalyzer is a Python command-line application for recording and analysing
expenses. It builds on the Week 1 CSV cleaning and Week 2 class/module work, and
uses SQLite for persistent storage in Week 3.

## Features

- Store expenses in an SQLite database (`expenses.db`).
- Import cleaned expense records from a CSV file.
- Prevent exact duplicate records from being imported twice.
- Add, list, and summarise expenses from the command line.
- Display category totals using SQL `GROUP BY`.
- Filter summaries by month using a parameterised SQL `WHERE date LIKE ?` query.
- Validate dates, categories, descriptions, and positive finite amounts.
- Display friendly errors for missing files and invalid CSV data.

## Requirements

- Python 3.9 or later (no third-party packages required).

## Project structure

```text
ExpenseAnalyzer/
├── data/
│   └── expenses.csv
├── db.py
├── main.py
├── storage.py
├── tracker.py
├── README.MD
└── .gitignore
```

The SQLite database is created automatically as `expenses.db` when a command runs.
It is a local runtime file and is excluded from Git.

## Run the application

Open a terminal in the project folder.

Show available commands:

```bash
python main.py --help
```

Import the default CSV file:

```bash
python main.py import
```

Import a specific CSV file:

```bash
python main.py import data/expenses.csv
```

Add an expense:

```bash
python main.py add --date 2026-12-30 --category Food --description Dinner --amount 200
```

List all expenses:

```bash
python main.py list
```

Show all-time summary:

```bash
python main.py summary
```

Show a monthly summary:

```bash
python main.py summary --month 2026-12
```

## Database and safety notes

- SQL statements use `?` placeholders for values.
- CSV rows are validated before being inserted.
- Exact duplicates (same date, category, description, and amount) are skipped.
- Re-running an import does not add the same records again.
- `expenses.db` is local data; back it up separately if needed.

## Technologies and concepts

- Python
- `sqlite3`
- `csv` and `json`
- `argparse`
- Classes and modules
- SQL `INSERT`, `SELECT`, `GROUP BY`, and parameterised queries
- Exception handling and input validation

## Internship progress

- Week 1: CSV reader and expense summariser — completed.
- Week 2: Classes, modules, and clean data — completed.
- Week 3: SQLite integration, command-line arguments, and error handling — completed.

## Author

Poovarasan R

SkillMe — Python Engineering Internship
