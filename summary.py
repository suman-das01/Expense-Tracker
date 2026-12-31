from decimal import Decimal, InvalidOperation


def totals(rows):
    result = {}
    for index, row in enumerate(rows, 1):
        try:
            amount = Decimal(str(row["amount"]))
            category = str(row.get("category") or "Other").strip() or "Other"
        except (KeyError, TypeError, InvalidOperation) as error:
            raise ValueError(f"Invalid expense at row {index}") from error
        if not amount.is_finite() or amount <= 0:
            raise ValueError(f"Invalid amount at row {index}")
        result[category] = result.get(category, Decimal(0)) + amount
    return result
