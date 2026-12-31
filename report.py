import argparse
import json
from datetime import datetime
from pathlib import Path
from summary import totals


def read(path, month=None):
    rows = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise ValueError("Expected a list of expenses")
    if month:
        prefix = datetime.strptime(month, "%Y-%m").strftime("%Y-%m-")
        rows = [r for r in rows if str(r.get("date", "")).startswith(prefix)]
    return totals(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", default="expenses.json")
    parser.add_argument("--month", help="YYYY-MM")
    args = parser.parse_args()
    try:
        report = read(args.file, args.month)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for name, amount in sorted(report.items()):
        print(f"{name}: {amount:.2f}")
    print(f"Total: {sum(report.values()):.2f}")
