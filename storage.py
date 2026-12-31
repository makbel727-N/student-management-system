"""Save and load student records using a JSON file."""
import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.json")


def load_records():
    """Return a list of dictionaries, or an empty list if there is no file yet."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("Warning: students.json is damaged. Starting with an empty list.")
        os.replace(DATA_FILE, DATA_FILE + ".bak")
        return []


def save_records(records):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)
