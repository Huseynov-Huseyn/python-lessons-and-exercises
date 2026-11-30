import os
from pathlib import Path

reader = open("Writing_Folder/Students.csv")

try:
    pass
finally:
    reader.close()
# r=read | FileNotFoundError | reading the file
# w=write | created by | clear inside and write it
# a= append | created by | add to the end
# x= exclusive creation |created by | FileExistsError
# r+=read and write | FileNotFoundError | changing
with open("Writing_Folder/Students.csv", mode="r") as file:
    file.read()

# encoding must be always utf-8
# use 'utf-8-sig' for writing file from excel files
# unicode error = UnicodeDecodeError
with open("Reading_Folder/test.txt", "r", encoding="utf-8") as file:
    # print(file.readline(5))
    # print(file.readlines())
    lines = file.readline()
    while lines != "":
        print(lines, end=" ")
        lines = file.readline()

# best practice for reading files. use this for big files because read and readlines used too much ram
# in big files
with open("Reading_Folder/test.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        print(line)

with open("Writing_Folder/out.txt", "w", encoding="utf-8") as f:
    # write() accept only string, if you want ot add number. use str()
    f.write("Salam\n")
    f.writelines(["a\n", "b\n"])

try:
    with open("data.csv", "r", encoding="utf-8") as f:
        data = f.read()
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("You don't have permission!")
except UnicodeDecodeError:
    print("Encoding is false")

BASE_DIR = Path(__file__).parent  # 25FileHandling qovluğu

for root, dirs, files in os.walk(BASE_DIR):
    print("Folder:", root)
    print("  Sub Folders:", dirs)
    print("  Files:", files)

for root, dirs, files in os.walk(BASE_DIR):
    for name in files:
        if name.endswith(".json"):
            print(os.path.join(root, name))
