"""
MEMBER C owns this file.
Part A steps 1-2: read the JSON and explore its structure
Description: Loads the employees JSON file and explores its structure
             (top-level keys, one full record, every key path with its type).
"""
import json
from collections import Counter
from config import DATA_FILE

def load_json(path=DATA_FILE):
    # Open the file and read it, we get back a dictionary
    try:
        with open(path, encoding="utf-8") as f: 
            data = json.load(f) 
    except FileNotFoundError:
        print(f"Error: file not found -> {path}")
        raise SystemExit
    except json.JSONDecodeError:
        print(f"Error: {path} is not a valid JSON file")
        raise SystemExit

    # The file looks like {"employees": [ {...}, {...} ]}
    # .get() gives an empty list if the key "employees" does not exist
    return data.get("employees", [])


def print_top_level(path=DATA_FILE):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    print(f"Root type: {type(data).__name__}")

    # For each key at the top, print its type and its length
    for key in data:
        value = data[key]
        print(f"  '{key}': {type(value).__name__} {len(value)}")


def print_one_record(employees, index=0):
    # indent=2 makes the JSON easy to read
    print(json.dumps(employees[index], indent=2, ensure_ascii=False))


def explore(obj, path="", found=None):
    # First call: create the counter
    if found is None:
        found = Counter()

    if isinstance(obj, dict):
        # A dictionary: go inside each key
        for key in obj:
            explore(obj[key], path + "/" + key, found)
    elif isinstance(obj, list):
        # A list: go inside each item, and write [] in the path
        for item in obj:
            explore(item, path + "[]", found)
    else:
        # A simple value (str, int, bool...): count it
        found[(path, type(obj).__name__)] += 1

    return found


def print_structure(employees):
    # One counter shared by all employees
    found = Counter()
    for emp in employees:
        explore(emp, "employee", found)

    print(f"{'PATH':<75} {'TYPE':<8} COUNT")
    print("-" * 95)
    for (path, type_name), count in sorted(found.items()):
        print(f"{path:<75} {type_name:<8} {count}")


if __name__ == "__main__":
    # Quick test: python loader.py
    emps = load_json()
    print(f"Loaded {len(emps)} employees\n")
    print_top_level()
    print_one_record(emps)
    print_structure(emps)