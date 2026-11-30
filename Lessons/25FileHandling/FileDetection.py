import os
from pathlib import Path


def is_exists(path):
    if os.path.exists(path):
        print(f"The location '{path}' exists")
        if os.path.isfile(path):
            print("This is a file")
        elif os.path.isdir(path):
            print("This is a folder")
    else:
        print(f"The location doesn't exists")


file_path = "Writing_Folder/test.txt"
file_path2 = "C:\\Users\\lazim\\PycharmProjects\\Python-Begining\\Lessons\\24ExceptionHandling\\eafp_lbyl_exception.py"
is_exists(file_path)
is_exists(file_path2)

BASE_DIR = Path(__file__).parent
main_path = BASE_DIR / "Writing_Folder" / "test.txt"
is_exists(main_path)
