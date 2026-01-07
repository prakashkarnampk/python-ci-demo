import sys
import json
from pathlib import Path
from typing import List

TODO_FILE = Path("todos.json")


def load_todos() -> List[dict]:
    """Load todos from JSON file."""
    if TODO_FILE.exists():
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    return []


def save_todos(todos: List[dict]):
    """Save todos to JSON file."""
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=2)


def add_todo(task: str):
    """Add a new todo task."""
    todos = load_todos()
    todos.append({"task": task, "done": False})
    save_todos(todos)
    print(f"✅ Added: {task}")


def list_todos():
    """List all todos."""
    todos = load_todos()
    if not todos:
        print("📝 No todos yet!")
        return
    for i, todo in enumerate(todos, 1):
        status = "✅" if todo["done"] else "⏳"
        print(f"{i}. {status} {todo['task']}")


def complete_todo(index: int):
    """Mark a todo as complete."""
    todos = load_todos()
    if 1 <= index <= len(todos):
        todos[index - 1]["done"] = True
        save_todos(todos)
        print(f"✅ Completed todo #{index}")
    else:
        print("❌ Invalid todo number")


def main():
    """Main CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage: python app.py [add|list|complete] [args]")
        sys.exit(1)

    command = sys.argv[1]
    
    if command == "add" and len(sys.argv) == 3:
        add_todo(sys.argv[2])
    elif command == "list":
        list_todos()
    elif command == "complete" and len(sys.argv) == 3:
        complete_todo(int(sys.argv[2]))
    else:
        print("❌ Unknown command or missing arguments")
        sys.exit(1)


if __name__ == "__main__":
    main()
