
import argparse
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "tasks.json"


def load_tasks():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=4))


def add_task(title, due):
    tasks = load_tasks()
    task_id = max([t["id"] for t in tasks], default=0) + 1

    tasks.append({
        "id": task_id,
        "title": title,
        "due": due,
        "status": "pending"
    })

    save_tasks(tasks)
    print(f"Task added successfully! ID: {task_id}")


def list_tasks(status=None, due=None):
    tasks = load_tasks()

    if status:
        tasks = [t for t in tasks if t["status"] == status]

    if due:
        tasks = [t for t in tasks if t["due"] == due]

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(
            f'{task["id"]}. {task["title"]} | '
            f'Due: {task["due"]} | Status: {task["status"]}'
        )


def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            save_tasks(tasks)
            print("Task completed!")
            return

    print("Task not found.")


def main():
    parser = argparse.ArgumentParser(
        description="Command Line Task Manager"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("title")
    add_parser.add_argument("--due", required=True)

    list_parser = subparsers.add_parser("list")
    list_parser.add_argument(
        "--status", choices=["pending", "completed"]
    )
    list_parser.add_argument("--due")

    complete_parser = subparsers.add_parser("complete")
    complete_parser.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.title, args.due)

    elif args.command == "list":
        list_tasks(args.status, args.due)

    elif args.command == "complete":
        complete_task(args.id)


if __name__ == "__main__":
    main()
