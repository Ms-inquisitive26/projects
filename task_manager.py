import json
from pathlib import Path
import argparse
import datetime

# File to store tasks
DB_PATH = Path("tasks.json")

def load_tasks():
    """Load tasks from the JSON file."""
    if not DB_PATH.exists():
        return []
    return json.loads(DB_PATH.read_text())

def save_tasks(tasks):
    """Save tasks back to the JSON file."""
    DB_PATH.write_text(json.dumps(tasks, indent=2))

def add_task(title, due=None):
    """Add a new task to the list."""
    tasks = load_tasks()
    task = {
        "id": (max([t["id"] for t in tasks]) + 1) if tasks else 1,
        "title": title,
        "done": False,
        "created_at": datetime.datetime.utcnow().isoformat(),
        "due": due
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: {task['title']}")

def list_tasks(show_all=False):
    """List all tasks (default: only incomplete ones)."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python task_manager.py add \"Buy milk\"")
        return
    
    for t in tasks:
        if not show_all and t["done"]:
            continue
        status = "✅" if t["done"] else "⬜"
        due = f" (due {t['due']})" if t.get("due") else ""
        print(f"{t['id']}. {status} {t['title']}{due}")

def delete_task(task_id):
    """Delete a task by ID."""
    tasks = load_tasks()
    new = [t for t in tasks if t["id"] != task_id]
    
    if len(new) == len(tasks):
        print(f"No task with id {task_id}")
    else:
        save_tasks(new)
        print(f"Deleted task {task_id}")

def complete_task(task_id):
    """Mark a task as completed."""
    tasks = load_tasks()
    found = False
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            found = True
    if not found:
        print(f"No task with id {task_id}")
    else:
        save_tasks(tasks)
        print(f"Completed task {task_id}")

def parse_args():
    """Set up argparse commands."""
    p = argparse.ArgumentParser(description="Simple Task Manager CLI")
    sub = p.add_subparsers(dest="cmd")

    a = sub.add_parser("add")
    a.add_argument("title", type=str)
    a.add_argument("--due", type=str, default=None)

    l = sub.add_parser("list")
    l.add_argument("--all", action="store_true")

    d = sub.add_parser("delete")
    d.add_argument("id", type=int)

    c = sub.add_parser("done")
    c.add_argument("id", type=int)

    return p.parse_args()

def main():
    args = parse_args()
    if args.cmd == "add":
        add_task(args.title, args.due)
    elif args.cmd == "list":
        list_tasks(args.all)
    elif args.cmd == "delete":
        delete_task(args.id)
    elif args.cmd == "done":
        complete_task(args.id)
    else:
        print("Use commands: add/list/delete/done")

if __name__ == "__main__":
    main()
