import csv
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
CONTACTS_FILE = DATA_DIR / "contacts.json"
NEW_CONTACTS_FILE = DATA_DIR / "new_contacts.txt"


def main():
    errors = []
    if not CONTACTS_FILE.exists():
        errors.append("Contacts.json doesn't exist!")
    if not NEW_CONTACTS_FILE.exists():
        errors.append("new_contacts.txt doesn't exist!")
    if errors:
        for error in errors:
            print(error)
        sys.exit(1)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    phones, datas = read_contacts()
    contacts, added, duplicates, malformed = read_new_contacts(phones)
    all_contacts = datas + contacts
    all_contacts.sort(key=lambda d: d["name"])
    write_updated_json(all_contacts)
    write_updated_csv(all_contacts)
    contacts_cities = count_cities(all_contacts)
    write_updated_txt(sorted(contacts_cities.keys()))
    show_info(added, duplicates, malformed, len(all_contacts), contacts_cities)
    log(added, duplicates, malformed, len(all_contacts))


def read_contacts():
    with open(CONTACTS_FILE, "r", encoding="utf-8") as file:
        phones = set()
        datas = json.load(file)
        for data in datas:
            phones.add(data["phone"])
        return phones, datas


def read_new_contacts(phones):
    with open(NEW_CONTACTS_FILE, "r", encoding="utf-8") as file:
        added = 0
        duplicates = 0
        malformed = 0
        contacts = list()
        for line in file:
            line = line.strip()
            if len(line) == 0:
                continue
            items = list()
            for item in line.split(";"):
                items.append(item.strip())
            if len(items) != 3 or "" in items:
                malformed += 1
                continue
            if items[1] in phones:
                duplicates += 1
                continue
            name, phone, city = items
            contact = {"name": name, "phone": phone, "city": city}
            contacts.append(contact)
            phones.add(phone)
            added += 1
        return contacts, added, duplicates, malformed


def write_updated_json(contacts):
    with open(OUTPUT_DIR / "contacts_updated.json", "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4, ensure_ascii=False)


def write_updated_csv(contacts):
    with open(OUTPUT_DIR / "contacts.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "phone", "city"])
        writer.writeheader()
        writer.writerows(contacts)


def count_cities(all_contacts):
    contacts_cities = dict()
    for contact in all_contacts:
        if contact["city"] in contacts_cities:
            contacts_cities[contact["city"]] += 1
        else:
            contacts_cities[contact["city"]] = 1
    return contacts_cities


def write_updated_txt(cities):
    with open(OUTPUT_DIR / "cities.txt", "w", encoding="utf-8") as file:
        for city in cities:
            file.write(city + "\n")


def show_info(added, duplicates, malformed, total, contacts_cities):
    print(
        f"Added contact: {added}, Duplicate contact: {duplicates}, Malformed contact: {malformed}, Total now: {total}")
    contacts_cities = dict(sorted(contacts_cities.items(), key=lambda item: (-item[1], item[0])))
    for key, value in contacts_cities.items():
        print(f"{key}: {value}")


def log(added, duplicates, malformed, total):
    with open(OUTPUT_DIR / "contact_log.txt", "a", encoding="utf-8") as file:
        file.write(f"added={added} duplicates={duplicates} malformed={malformed} total={total}\n")


if __name__ == "__main__":
    main()
