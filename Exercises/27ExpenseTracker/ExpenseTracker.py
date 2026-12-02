"""
TASK B - MEDIUM: "Expense Tracker"
==================================
Goal: Read a csv with messy values, calculate totals, and produce
      csv, json and a nicely formatted text report.

Input files (already provided in the data/ folder, do NOT modify them):
    data/expenses.csv    columns: date, category, amount, note
    data/budget.json     monthly limit for every category, for example
                         {"Food": 300, "Rent": 600, ...}

HOW THIS TASK IS ORGANISED
--------------------------
The parts are written in the order in which you should build the program.
Each part uses what the previous part prepared.

PART 0 - Project setup
----------------------
Define these constants at the top of the file:
    BASE_DIR, DATA_DIR, OUTPUT_DIR, EXPENSES_FILE, BUDGET_FILE

At the start of main():
 1. Check that both input files exist. Print every missing file and
    exit with code 1 if any is missing.
 2. Create OUTPUT_DIR if it does not exist yet.

PART 1 - Load the budget
------------------------
 3. Read budget.json into a dictionary: category -> monthly limit.
    You need it in Part 2 (to know which categories are allowed)
    and in Part 3 (to find over-budget months).

PART 2 - Validate the expenses
------------------------------
 4. Read expenses.csv with csv.DictReader. Strip spaces around every value.
 5. A row is "rejected" for the FIRST rule below that it breaks
    (check them in this order and store only that one reason, written
    exactly like this):
       1. category is empty                    -> "category is empty"
       2. category is not a key of budget.json -> "unknown category"
            (the match is case-sensitive: "food" is NOT "Food")
       3. amount is empty                      -> "amount is empty"
       4. amount is not a number               -> "amount is not a number"
       5. amount is 0 or negative              -> "amount must be positive"
    Real-world detail: some amounts are written with a decimal COMMA
    (for example "12,50"). Treat them as 12.50 before you check rules 4 and 5.
 6. Valid rows    -> output/clean_expenses.csv
        columns: date,category,amount,note   (amount with 2 decimals, e.g. 12.50)
    Rejected rows -> output/rejected_expenses.csv
        the original four columns (amount exactly as it was in the file)
        + an extra column "reason"

PART 3 - Calculations (do not write any file here)
--------------------------------------------------
 7. From the clean rows calculate:
      - total_spent
      - spent_by_category   (category -> total)
      - spent_by_month      (month "YYYY-MM" -> total)
      - biggest_expense     (date, category, amount of the single biggest
                             expense)
      - over_budget         every (month, category) pair whose total is
                             bigger than that category's monthly limit:
                             month, category, spent, budget, over_by
    Round money to 2 decimal places.
    Sorting rules:
      - spent_by_category: biggest total first; equal totals sorted A to Z
      - spent_by_month: oldest month first
      - over_budget: by month, then by category (A to Z)
    Tie-break for biggest_expense: the earlier date wins; if the date is the
    same too, the category that comes first A to Z wins.

PART 4 - Write the results
--------------------------
 8. output/summary.json with exactly these keys, in this order:
        {
          "total_spent": ...,
          "expenses_accepted": ...,
          "expenses_rejected": ...,
          "spent_by_category": {...},
          "spent_by_month": {...},
          "biggest_expense": {"date": ..., "category": ..., "amount": ...},
          "over_budget_count": ...
        }
    Write it safely: first output/summary.json.tmp, then rename it to
    summary.json. If writing fails, delete the .tmp file.
 9. output/over_budget.csv   columns: month,category,spent,budget,over_by
                             (money with 2 decimals; header even if empty)
10. output/report.txt        a human-readable report in EXACTLY this layout
                             (the numbers below are just an example):

        EXPENSE REPORT
        ==============
        Total spent: 1000.00
        Accepted: 10   Rejected: 2

        Spent by category
        -----------------
        Rent            600.00
        Food            400.00
        ...

        Over budget
        -----------
        2026-01  Food            20.00
        ...

    - Category names are left-aligned in a width of 12 characters and
      amounts are right-aligned in a width of 10 characters with 2 decimals.
    - In the "Over budget" section: the month, two spaces, the category
      left-aligned in 12 characters, then over_by right-aligned in 10 characters.
    - If nothing is over budget, write the single word "None" under the heading.
    (Hint: f-strings can align text: f"{name:<12}{amount:>10.2f}")

PART 5 - Reliability
--------------------
11. Wrap main() so that these errors are caught, each with its own clear
    message and exit code 1:
        FileNotFoundError, PermissionError,
        json.JSONDecodeError (corrupted budget.json),
        UnicodeDecodeError (a file is not valid UTF-8)

CHECKLIST
---------
[ ] encoding="utf-8" everywhere; newline="" for csv; ensure_ascii=False for json
[ ] Paths are built with pathlib and work from any directory
[ ] Rejected rows have exactly the reasons written above
[ ] Amounts with a decimal comma are accepted
[ ] Running the program twice gives identical output files
[ ] No bare `except Exception`
[ ] Small functions + a main() that runs the steps in order

# ======== WRITE YOUR CODE BELOW ========
"""
