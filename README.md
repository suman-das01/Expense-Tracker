# Expense Tracker

Run `python expense_tracker.py` from the project directory with Python 3 and Tk installed. The desktop app reads and writes expenses.json in the working directory. Back it up before editing. The file is tracked by Git, so keep personal records in a separate local copy outside the repository.

## Read-only reports

```sh
python report.py --file examples/demo.json --month 2027-01
python report.py --file expenses.local.json
python -m unittest -v
```

The first command shows Food and Total of 80.00. For the second command supply your own local JSON list. Each entry needs a positive amount. Dates should use YYYY-MM-DD for monthly filtering. Missing categories appear under Other.
