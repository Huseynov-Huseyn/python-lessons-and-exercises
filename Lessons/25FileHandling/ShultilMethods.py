import os
from pathlib import Path

# shutil.copy("a.txt", "Backup/a.txt")
# shutil.move("a.txt", "Backup/a.txt")
# Path("a.txt").unlink()
# shutil.rmtree("Backup")

# Path("a.txt").rename("b.txt")
# Path("b.txt").rename("a.txt")
print(Path("a.txt").stat().st_size)
os.listdir("Writing_Folder")

# Using backup useful,because program can crash while executing action. that can damage file
# Use backup and after that rename the file
temp = Path("report.json.tmp")
temp.write_text("asfasdas", encoding="utf-8")
temp.replace("Writing_Folder/report.json")
