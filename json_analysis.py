"""
json_analysis.py - MAIN RUNNER for Part A (Member C owns this file; it only calls the others).

Student(s): <names>
Project: Project 2, Part A: JSON data analysis and visualization
Description: Runs the whole pipeline in order:
             load (C: loader.py) -> flatten + export (A: flatten.py) -> analysis + plots (B: analysis.py)
AI-generated code: <X>%. We confirm that we understand all the code.
Usage: python json_analysis.py
"""
from analysis import run_analysis
from flatten import build_dataframe, export_csv
from loader import load_json, print_one_record, print_structure, print_top_level


def main():
    # Steps 1-2 (Member C): read + explore
    print("=== STEP 1: top-level structure ===")
    print_top_level()
    employees = load_json()
    print(f"\nLoaded {len(employees)} employees")
    print("\n=== One full employee record ===")
    print_one_record(employees)
    print("\n=== STEP 2: all key paths ===")
    print_structure(employees)

    # Steps 3 + 6 (Member A): flatten + export
    print("\n=== STEP 3/6: flatten and export ===")
    df = build_dataframe(employees)
    export_csv(df)

    # Steps 4-5 (Member B): analysis + visualization
    print("\n=== STEP 4/5: analysis and plots ===")
    run_analysis(df)


if __name__ == "__main__":
    main()
