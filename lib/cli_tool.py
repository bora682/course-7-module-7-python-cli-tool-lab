# lib/cli_tool.py
import argparse
from lib.models import Task, User  # important: package import

users = {}

def add_task(args):
    user = users.get(args.user)
    if not user:
        user = User(args.user)
        users[args.user] = user
    task = Task(args.title)
    user.add_task(task)

def complete_task(args):
    user = users.get(args.user)
    if not user:
        print("User not found.")
        return
    task = user.get_task_by_title(args.title)
    if not task:
        print("Task not found.")
        return
    task.complete()

def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers()

    p_add = subparsers.add_parser("add-task", help="Add a task for a user")
    p_add.add_argument("user")
    p_add.add_argument("title")
    p_add.set_defaults(func=add_task)

    p_done = subparsers.add_parser("complete-task", help="Complete a user's task")
    p_done.add_argument("user")
    p_done.add_argument("title")
    p_done.set_defaults(func=complete_task)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
