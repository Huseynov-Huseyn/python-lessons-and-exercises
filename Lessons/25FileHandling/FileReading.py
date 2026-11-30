import csv
import json

# Return String
file_path = "Reading_Folder/test.txt"
with open(file_path, "r") as file:
    content = file.read()
    print(type(content))
    print(content)

# Return List
file_path_json = "Reading_Folder/test.json"
with open(file_path_json, "r") as file:
    content = json.load(file)
    for data in content:
        print(data)
        print(data['age'])
    print(type(content))
    print(content)

# Return dict
file_path_csv = "Reading_Folder/test.csv"
with open(file_path_csv, "r") as file:
    content = csv.reader(file)
    for line in content:
        print(line)
    print(type(content))
    print(content)

with open(file_path_csv, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], int(row["age"]))
    print(reader)
