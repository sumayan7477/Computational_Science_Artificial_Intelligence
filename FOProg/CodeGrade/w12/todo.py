# Exercise 12.2 - To-Do List command-line program
# GIVEN FILE: you don't need to change this file, and you don't submit it.
#
# This program uses the functions in YOUR file todo_functions.py.
# Put both files in the same folder and run, for example:
#     python todo.py add Buy milk
#     python todo.py list
#     python todo.py done 1

import sys
import json

from todo_functions import parse_arguments, add_task, mark_done, format_tasks

TASKS_FILE = "tasks.json"
USAGE = "Usage: python todo.py add <title> | list | done <number>"


def load_tasks():
    """Read the tasks from tasks.json. If the file does not exist yet, return an empty list."""
    try:
        file = open(TASKS_FILE, "r", encoding="utf-8")
    except FileNotFoundError:
        return []
    tasks = json.load(file)
    file.close()
    return tasks


def save_tasks(tasks):
    """Write the tasks to tasks.json."""
    file = open(TASKS_FILE, "w", encoding="utf-8")
    json.dump(tasks, file, indent=2)
    file.close()


def main(args):
    """args is the list of command-line arguments without the program name."""
    command, value = parse_arguments(args)
    tasks = load_tasks()

    if command == "add":
        number = add_task(tasks, value)
        save_tasks(tasks)
        print(f"Added task {number}: {value}")
    elif command == "list":
        lines = format_tasks(tasks)
        for line in lines:
            print(line)
    elif command == "done":
        if mark_done(tasks, value):
            save_tasks(tasks)
            print(f"Task {value} marked as done.")
        else:
            print(f"Error: task {value} does not exist.")
    else:
        print(USAGE)


if __name__ == "__main__":
    main(sys.argv[1:])