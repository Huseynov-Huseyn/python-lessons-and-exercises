import csv
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
INPUT_FILES = {
    "budget": DATA_DIR / "budget.json",
    "expenses": DATA_DIR / "expenses.csv"
}
OUTPUT_FILES = {
    "clean_expenses": OUTPUT_DIR / "clean_expenses.csv",
    "rejected_expenses": OUTPUT_DIR / "rejected_expenses.csv",
    "summary": OUTPUT_DIR / "summary.json",
    "over_budget": OUTPUT_DIR / "over_budget.csv",
    "report": OUTPUT_DIR / "report.txt"
}
CLEAN_EXPENSES_COLUMNS = ["date", "category", "amount", "note"]
REJECTED_EXPENSES_COLUMNS = ["date", "category", "amount", "note", "reason"]


def check_files():
    missing = []
    for path in INPUT_FILES.values():
        if not path.exists():
            missing.append(path)
    for path in missing:
        print(f"Missing input file: {path}")
    if missing:
        sys.exit(1)


def main():
    check_files()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    budget = read_budget()
    valid_rows, rejected_rows = (read_expenses(budget))
    write_csv(valid_rows, OUTPUT_FILES["clean_expenses"], CLEAN_EXPENSES_COLUMNS)
    write_csv(rejected_rows, OUTPUT_FILES["rejected_expenses"], REJECTED_EXPENSES_COLUMNS)
    total_spent, spent_by_category, spent_by_month, biggest_expense, over_budget = calculate_rows(valid_rows, budget)
    summary = {"total_spent": total_spent, "expenses_accepted": len(valid_rows),
               "expenses_rejected": len(rejected_rows),
               "spent_by_category": spent_by_category, "spent_by_month": spent_by_month,
               "biggest_expense": biggest_expense, "over_budget_count": len(over_budget)}
    write_summary(summary)
    write_csv(over_budget, OUTPUT_FILES["over_budget"], ["month", "category", "spent", "budget", "over_by"])
    text = write_report_text(total_spent, valid_rows, rejected_rows, spent_by_category, over_budget)
    write_report(text)


def read_budget():
    with open(INPUT_FILES["budget"], "r", encoding="utf-8") as file:
        budget = json.load(file)
        return budget


def read_expenses(budget):
    with open(INPUT_FILES["expenses"], "r", encoding="utf-8", newline="") as file:
        valid_rows = list()
        rejected_rows = list()
        expenses = csv.DictReader(file)
        for row in expenses:
            for key in row:
                row[key] = row[key].strip()
            response_category = check_category(row["category"], budget)
            if response_category:
                print(response_category)
                row["reason"] = response_category
                rejected_rows.append(row)
                continue
            else:
                response_amount = check_amount(row["amount"])
                if response_amount:
                    print(response_amount)
                    row["reason"] = response_amount
                    rejected_rows.append(row)
                    continue
            row["amount"] = row["amount"].replace(",", ".")
            valid_rows.append(row)
        return valid_rows, rejected_rows


def check_amount(amount):
    if amount == "":
        return "amount is empty"
    amount = amount.replace(",", ".")
    try:
        value = float(amount)
    except ValueError:
        return "amount is not a number"
    if value <= 0:
        return "amount must be positive"
    return None


def check_category(category, budget):
    if category == "":
        return "category is empty"
    if category not in budget:
        return "unknown category"
    return None


def write_csv(rows, path, header):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)


def calculate_rows(rows, budgets):
    total_spent = 0
    spent_by_category = {}
    spent_by_month = {}
    over_budget = []
    monthly_category = {}
    for row in rows:
        amount = float(row["amount"])
        category = row["category"]
        month = row["date"][:7]

        total_spent += amount
        spent_by_category[category] = spent_by_category.get(category, 0) + amount
        spent_by_month[month] = spent_by_month.get(month, 0) + amount
        monthly_category[(month, category)] = monthly_category.get((month, category), 0) + amount

    for (month, category), amount in monthly_category.items():
        limit = budgets[category]
        if amount > limit:
            over_budget.append(
                {"month": month, "category": category, "spent": round(amount, 2), "budget": limit,
                 "over_by": round(float(amount - limit), 2)})
    total_spent = round(total_spent, 2)
    spent_by_category = {key: round(value, 2) for key, value in spent_by_category.items()}
    spent_by_month = {key: round(value, 2) for key, value in spent_by_month.items()}
    biggest_row = min(rows, key=lambda r: (-float(r["amount"]), r["date"], r["category"]))
    biggest_expense = {"date": biggest_row["date"], "category": biggest_row["category"],
                       "amount": round(float(biggest_row["amount"]), 2)}
    over_budget.sort(key=lambda item: (item["month"], item["category"]))
    spent_by_category = dict(sorted(spent_by_category.items(), key=lambda item: (-item[1], item[0])))
    spent_by_month = dict(sorted(spent_by_month.items(), key=lambda item: (item[0])))
    return total_spent, spent_by_category, spent_by_month, biggest_expense, over_budget


def write_summary(summary):
    tmp = OUTPUT_FILES["summary"].with_name(OUTPUT_FILES["summary"].name + ".tmp")
    try:
        with open(tmp, "w", encoding="utf-8") as file:
            json.dump(summary, file, indent=4, ensure_ascii=False)
        tmp.replace(OUTPUT_FILES["summary"])
    except (OSError, ValueError, TypeError):
        tmp.unlink(missing_ok=True)
        raise


def write_report_text(total_spent, valid_rows, rejected_rows, spent_by_category, over_budget):
    reports = []
    reports.append(f"{'EXPENSE REPORT':^30}")
    reports.append("=" * 30)
    reports.append(f"{'Total spent:':<12} {total_spent:>17.2f}")
    reports.append(f"{'Accepted: '}{len(valid_rows):<9}{'Rejected: '}{len(rejected_rows)}")
    reports.append("")
    reports.append(f"{'Spent by category':^30}")
    reports.append("-" * 30)
    for key, value in spent_by_category.items():
        reports.append(f"{key:<16}{value:>14.2f}")
    reports.append("")
    reports.append(f"{'Over budget':^30}")
    reports.append("-" * 30)
    if len(over_budget) == 0:
        reports.append("None")
    else:
        for item in over_budget:
            reports.append(f"{item['month']}{"  "}{item['category']:<12}{item['over_by']:>9.2f}")
    return reports


def write_report(lines):
    with open(OUTPUT_FILES["report"], "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as error:
        print(f"File not found: {error.filename}")
        sys.exit(1)
    except PermissionError as error:
        print(f"Permission denied: {error.filename}")
        sys.exit(1)
    except json.JSONDecodeError as error:
        print(f"budget.json is corrupted: {error}")
        sys.exit(1)
    except UnicodeDecodeError as error:
        print(f"A file is not valid UTF-8: {error.reason}")
        sys.exit(1)
