"""
TASK 1 - BEGINNER: "Student Records System"
=============================================
Goal: Apply the first file handling skills you have learned.

Input files (already provided in the data/ folder, do NOT modify them):
    data/students.csv   -> columns: name, age, grade
    data/notes.txt      -> plain text file

Output files (your program creates them inside the output/ folder):
    output/passed.txt
    output/summary.json
    output/log.txt

STEPS
-----
1. Check with os.path that data/students.csv exists.
   If it does not, print a clear message and stop the program.

2. Create the output/ folder if it does not exist yet.

3. Read data/notes.txt and print every line with its number:
       1: Bu gün fayllarla ...
       2: Əsas rejimlər ...
   (No extra blank lines should appear in the output.)

4. Read students.csv with the csv module (skip the header row).
   - Print every student.
   - Convert the grade column to int.

5. Write the names of students with a grade of 50 or higher
   to output/passed.txt (one name per line).

6. Collect the following into a dictionary and write it to
   output/summary.json:
       - total_students
       - passed_count
       - failed_count
       - average_grade        (rounded to 2 decimal places)
       - top_student          (the name of the student with the highest grade)
   The JSON must be readable (indented) and Azerbaijani letters
   must stay readable.

7. Every time the program runs, append ONE new line to output/log.txt.
   Old lines must not be deleted. The line should look like this:
       Program started: 10 students read
   Run the program 3 times and check that the file has 3 lines.

8. Protect all reading operations with try/except.
   The program must not crash if a file is missing or a grade is not a number.

CHECKLIST (tick these yourself)
-------------------------------
[ ] Every file is opened with `with open(...)`
[ ] encoding="utf-8" is used everywhere
[ ] newline="" is used when working with the csv module
[ ] log.txt grows on every run and is never overwritten
[ ] summary.json shows letters like "ə", "ı", "ş" and not \u0259

# ======== WRITE YOUR CODE BELOW ========
"""
