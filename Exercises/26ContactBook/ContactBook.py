"""
TASK A - EASY: "Contact Book"
==============================
Goal: Practise the basics: reading json and txt, writing json, csv and txt,
      appending to a log, and setting up paths the way real programs do.

Input files (already provided in the data/ folder, do NOT modify them):
    data/contacts.json       list of contacts: name, phone, city
    data/new_contacts.txt    new contacts to add, one per line:
                             name;phone;city

HOW THIS TASK IS ORGANISED
--------------------------
The parts are written in the order in which you should build the program.
Each part uses what the previous part prepared.

PART 0 - Project setup
----------------------
Define these constants at the top of the file:
    BASE_DIR            the folder of THIS file (built from __file__)
    DATA_DIR            BASE_DIR / "data"
    OUTPUT_DIR          BASE_DIR / "output"
    CONTACTS_FILE       DATA_DIR / "contacts.json"
    NEW_CONTACTS_FILE   DATA_DIR / "new_contacts.txt"

Then, at the start of main():
 1. Check that both input files exist. Print every missing file and
    exit with code 1 if any is missing.
 2. Create OUTPUT_DIR if it does not exist yet.

PART 1 - Load the existing contacts
-----------------------------------
 3. Read contacts.json into a list of dictionaries.
 4. Collect all existing phone numbers into a set. (A set lets you check
    "is this phone already known?" quickly.)

PART 2 - Read the new contacts
------------------------------
 5. Read new_contacts.txt line by line (text mode, utf-8).
 6. For every line:
      - strip the line; if it is empty, ignore it (do not count it)
      - split it by ";" and strip the spaces around every part
      - the line is "malformed" if it does not have exactly 3 parts
        or if any part is empty -> count it and skip it
      - if the phone is already in the phone set (an old contact OR a contact
        added earlier from this file) -> count it as "duplicate" and skip it
      - otherwise add {"name": ..., "phone": ..., "city": ...} to the
        contacts list and add the phone to the phone set
    The program must never crash because of a bad line.

PART 3 - Write the results
--------------------------
 7. output/contacts_updated.json  all contacts sorted by name
                                  (Python's normal sorting), indented,
                                  with readable Azerbaijani letters.
 8. output/contacts.csv           the same contacts, header: name,phone,city
 9. output/cities.txt             every city once, sorted, one per line

PART 4 - Summary on the screen
------------------------------
10. Print these four numbers: contacts added, duplicates skipped,
    malformed lines skipped, total contacts now.
11. Print how many contacts live in each city, the biggest number first.
    If two cities have the same number, sort them A to Z.
        Bakı: 4
        Gəncə: 2
        ...

PART 5 - Log
------------
12. Append ONE line to output/contact_log.txt every time the program runs.
    Old lines must stay. Example line:
        added=4 duplicates=2 malformed=2 total=12
    This is the only file that is allowed to grow between runs.

CHECKLIST
---------
[ ] Every file is opened with `with open(...)` or pathlib's read_text/write_text
[ ] encoding="utf-8" everywhere; newline="" for the csv file
[ ] ensure_ascii=False in json.dump
[ ] Paths are built with pathlib, nothing like "data/contacts.json" as a plain string
[ ] Works when launched from another directory
[ ] Running the program twice gives the same json, csv and txt files
[ ] The code is split into small functions, and main() runs them in order

# ======== WRITE YOUR CODE BELOW ========
"""
