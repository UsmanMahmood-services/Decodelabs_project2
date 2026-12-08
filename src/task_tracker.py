"""A tiny JSON-backed command-line task tracker."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DEFAULT_FILE = Path("tasks.json")


def load_tasks(path: Path = DEFAULT_FILE) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Task file is not valid JSON: {path}") from exc
    if not isinstance(data, list):
        raise ValueError("Task file must contain a JSON list")
    return data


def save_tasks(tasks: list[dict[str, Any]], path: Path = DEFAULT_FILE) -> None:
    path.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")


def add_task(title: str, path: Path = DEFAULT_FILE) -> dict[str, Any]:
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty")
    tasks = load_tasks(path)
    task = {"id": max((item["id"] for item in tasks), default=0) + 1,
            "title": title, "completed": False}
    tasks.append(task)
    save_tasks(tasks, path)
    return task


def complete_task(task_id: int, path: Path = DEFAULT_FILE) -> bool:
    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks, path)
            return True
    return False


def format_tasks(tasks: list[dict[str, Any]]) -> str:
    if not tasks:
        return "No tasks yet. Add one with the 'add' command."
    return "\n".join(
        f"{task['id']}. [{'x' if task['completed'] else ' '}] {task['title']}"
        for task in tasks
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Manage a simple task list",
        epilog="Examples: add 'Learn Git'; list; complete 1",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    add_parser = commands.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task description")
    commands.add_parser("list", help="List all tasks")
    complete_parser = commands.add_parser("complete", help="Complete a task")
    complete_parser.add_argument("task_id", type=int, help="ID of the task")
    args = parser.parse_args()

    if args.command == "add":
        task = add_task(args.title)
        print(f"Added task {task['id']}: {task['title']}")
    elif args.command == "list":
        print(format_tasks(load_tasks()))
    elif args.command == "complete":
        if complete_task(args.task_id):
            print(f"Completed task {args.task_id}")
        else:
            parser.error(f"No task found with ID {args.task_id}")


if __name__ == "__main__":
    main()
