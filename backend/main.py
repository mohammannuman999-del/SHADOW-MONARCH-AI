import argparse
from backend.agents.registry import AGENTS, list_agents
from backend.core.task_manager import (
    create_task, load_tasks, approve_task
)

parser = argparse.ArgumentParser(description="MONARCH AI Manager")
parser.add_argument("command", choices=["agents", "task", "tasks", "approve"])
parser.add_argument("agent_or_id", nargs="?")
parser.add_argument("description", nargs="*")
args = parser.parse_args()

if args.command == "agents":
    list_agents()

elif args.command == "task":
    agent = (args.agent_or_id or "").upper()
    description = " ".join(args.description).strip()

    if agent not in AGENTS or not description:
        print("Usage: python -m backend.main task AIRA Your task")
    else:
        task = create_task(agent, description)
        print("TASK CREATED:", task["id"])
        print("STATUS:", task["status"])

elif args.command == "tasks":
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
    for task in tasks:
        print(f"#{task['id']} | {task['agent']} | {task['status']}")
        print(task["description"])

elif args.command == "approve":
    try:
        task_id = int(args.agent_or_id)
        print("APPROVED" if approve_task(task_id) else "Cannot approve task.")
    except (TypeError, ValueError):
        print("Usage: python -m backend.main approve TASK_ID")
