from pathlib import Path

BASE_DIR = Path(__file__).parent
print(BASE_DIR)

data_file = BASE_DIR / "Writing_Folder" / "Students.csv"
print(data_file.exists())
print(data_file.is_file())
print(data_file.is_dir())
print(data_file.name)
print(data_file.stem)
print(data_file.suffix)
print(data_file.parent)

if data_file.suffix == ".csv":
    print("This is CSV File")

# If output folder exists, don't do anything. Else create a folder
# Path("output").mkdir(parents=True, exist_ok=True)

# Read data_file with utf-8 standards
# text = data_file.read_text(encoding="utf-8")

# clean inside of out.txt and write 'salam' with utf-8 standards
# Path("out.txt").write_text("salam", encoding="utf-8")

# Write all csv files' full name inside Writing_Folder
for p in Path("Writing_Folder").glob("*.csv"):
    print(p)

# Write all csv files' full name inside Writing_Folder's parent
for p in Path("Writing_Folder").parent.rglob("*.csv"):
    print(p)
