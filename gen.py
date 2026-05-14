#!/usr/bin/env python3

import random
import sys
import os
from pathlib import Path

# Clears Terminal to avoid next player seeing the previous task
def clear_terminal():
    """Clear the terminal screen."""
    os.system("cls" if os.name == "nt" else "clear")

# Loads tasks from a file or stdin
def load_tasks(path):
    if path == "-":
        data = sys.stdin.read().splitlines()
    else:
        data = Path(path).read_text(encoding="utf-8").splitlines()

    # strip and ignore empty lines
    return [line.strip() for line in data if line.strip()]

# Main function to run the task generator
def main():
    # --- Get file path ---
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = input("Enter task file path (or '-' for stdin): ").strip()

    tasks = load_tasks(file_path)

    # Check Tasks exist in given file
    if not tasks:
        print("No tasks found.")
        sys.exit(1)

    # First Pull
    input("\nPress ENTER to receive your first task...")
    first_task = random.choice(tasks)

    print("\n=== FIRST TASK ===")
    print(first_task)

    # Second Pull
    inp = input("\nWould you like one more try? (y/n): ")
    if inp.lower() == "y":
        second_task = random.choice(tasks)
        print(second_task)
    else:
        input("\nPress ENTER to finish...")
        clear_terminal()
        sys.exit(0)

    # --- Finish ---
    input("\nPress ENTER to finish...")
    clear_terminal()

if __name__ == "__main__":
    main()