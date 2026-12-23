import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
TASK_FILE = ROOT / "data" / "tasks.json"

def load_tasks():
    if not TASK_FILE.exists():
        return []
    return json.loads(TASK_FILE.read_text())

def create_task(agent, description):
    tasks = load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1

    task = {
        "id": task_id,
        "agent": agent.upper(),
        "description": description,
        "status": "pending_approval",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    tasks.append(task)
    TASK_FILE.parent.mkdir(parents=True, exist_ok=True)
    TASK_FILE.write_text(json.dumps(tasks, indent=2))
    return task

def approve_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            if task["status"] != "pending_approval":
                return False
            task["status"] = "approved"
            TASK_FILE.write_text(json.dumps(tasks, indent=2))
            return True
    return False
