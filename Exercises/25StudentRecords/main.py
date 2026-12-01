import csv
import json
import os
import sys
from pathlib import Path

students = []

if os.path.exists("data/students.csv"):
    Path("output").mkdir(parents=True, exist_ok=True)
else:
    print("Students.csv file doesn't exist!")
    sys.exit()

try:
    with open("data/notes.txt", "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            print(f"{number}: {line.rstrip()}")
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("You don't have permission!")
except UnicodeDecodeError:
    print("Encoding is false")

try:
    with open("data/students.csv", "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                row["age"] = int(row["age"])
                row["grade"] = int(row["grade"])
            except ValueError as e:
                print(f"Skipped '{row['name']}': {e}")
                continue
            students.append(row)
            print(row["name"], row["age"], row["grade"])
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("You don't have permission!")
except UnicodeDecodeError:
    print("Encoding is false")

if len(students) == 0:
    print("Student list is empty!")
    sys.exit()

with open("output/passed.txt", "w", encoding="utf-8") as file:
    for student in students:
        if student["grade"] >= 50:
            file.write(f"{student['name']}\n")


def calculate_output():
    passed_students = 0
    total_grade = 0
    top_student = students[0]
    for person in students:
        total_grade += person["grade"]
        if person["grade"] >= 50:
            passed_students += 1
        if person["grade"] > top_student["grade"]:
            top_student = person
    output = dict()
    output["total_students"] = len(students)
    output["passed_count"] = passed_students
    output["failed_count"] = len(students) - passed_students
    output["average_grade"] = round(total_grade / len(students), 2)
    output["top_student"] = top_student["name"]
    return output


response = calculate_output()
with open("output/summary.json", "w", encoding="utf-8") as file:
    json.dump(response, file, indent=4, ensure_ascii=False)

with open("output/log.txt", "a", encoding="utf-8") as file:
    file.write(f"Program started: {len(students)} students read\n")
