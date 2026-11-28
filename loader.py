"""
loader.py - MEMBER C owns this file.

Student(s): <names>
Project: Project 2, Part A steps 1-2: read the JSON and explore its structure
Description: <write 1-2 lines about what this module does>
AI-generated code: <X>%. We confirm that we understand all the code.
"""
import json
from collections import Counter

from config import DATA_FILE


def load_json(path=DATA_FILE):
    """
    TODO: open the JSON file and return the LIST of employees.
    Hints:
      - the file looks like {"employees": [ {...}, {...} ]}
      - use json.load(f) inside `with open(path, ..., encoding="utf-8")`
      - handle FileNotFoundError and json.JSONDecodeError with a clear message
    """
    raise NotImplementedError("TODO (Member C): implement load_json")


def print_top_level(path=DATA_FILE):
    """
    TODO: print the top-level structure: the type of the root and, for each key,
    its type and its length (e.g. 'employees': list 2055).
    """
    raise NotImplementedError("TODO (Member C): implement print_top_level")


def print_one_record(employees, index=0):
    """
    TODO: print ONE full employee record in readable form.
    Hint: json.dumps(record, indent=2, ensure_ascii=False)
    """
    raise NotImplementedError("TODO (Member C): implement print_one_record")


def explore(obj, path="", found=None):
    """
    TODO: RECURSIVELY walk the nested data and count every key path with its type.
    Hints:
      - found = Counter() on the first call, keys like (path, type_name)
      - if obj is a dict   -> recurse into each value with path + "/" + key
      - if obj is a list   -> recurse into each item with path + "[]"
      - otherwise (a leaf) -> found[(path, type(obj).__name__)] += 1
      - return found
    """
    raise NotImplementedError("TODO (Member C): implement explore")


def print_structure(employees):
    """
    TODO: call explore() on every employee (sharing one Counter) and print a table:
    PATH | TYPE | COUNT, sorted by path. This is your 'schema' for the report.
    """
    raise NotImplementedError("TODO (Member C): implement print_structure")


if __name__ == "__main__":
    # Quick self-test: python loader.py
    emps = load_json()
    print(f"Loaded {len(emps)} employees\n")
    print_top_level()
    print_one_record(emps)
    print_structure(emps)
