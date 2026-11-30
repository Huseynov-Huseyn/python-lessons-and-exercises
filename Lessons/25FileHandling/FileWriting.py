import csv
import json

# Python writing files (txt,json,csv)
txt_data = "Hello World, whassup"

file_path = "Writing_Folder/output.txt"
with open(file_path, "w") as file:
    file.write(txt_data)
    print(f"Text file '{file_path}' was created!")

try:
    with open(file_path, "x") as file:
        file.write(txt_data)
        print(f"Text file '{file_path}' was created!")
except FileExistsError:
    print("This file already exists")

Employees = ["Huseyn", "Ali", "Farid"]

with open("Writing_Folder/Employees.txt", "w") as file:
    for employee in Employees:
        file.write(employee + "\n")
    print(f"Text file 'Writing_Folder/Employees.txt' was created!")

Employee = {
    "Name": "Huseyn",
    "Age": 21,
    "Job": "Developer"
}

with open("Writing_Folder/Employee.json", "w") as file:
    # ensure ascii used for utf-8 symbols
    json.dump(Employee, file, indent=4, ensure_ascii=False)
    print(f"JSON file 'Writing_Folder/Employee.json' was created!")

students = [
    ["Name", "Age", "Job"],
    ["Huseyn", 21, "Developer"],
    ["Farid", 21, "Sales"],
    ["Rauf", 21, "Business"],
]
with open("Writing_Folder/Students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    for row in students:
        writer.writerow(row)
    print(f"CSV file 'Writing_Folder/Students.csv' was created!")

with open("Writing_Folder/studentsOut.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "age", "grade"])
    writer.writeheader()
    writer.writerow({"name": "Ali", "age": 20, "grade": 79})
    # writer.writerows(list_of_dicts)
