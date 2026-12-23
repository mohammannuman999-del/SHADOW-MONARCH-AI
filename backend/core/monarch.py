from backend.agents.registry import AGENTS
from backend.core.task_manager import create_task, load_tasks

MASTER_NAME = "SHADOW MONARCH"

def team_status():
    return {
        "leader": MASTER_NAME,
        "leader_role": "Master Brain and Team Leader",
        "agents": AGENTS,
        "total_tasks": len(load_tasks())
    }

def assign_campaign(scene_type, concept):
    scene_type = scene_type.lower()

    if scene_type not in ("action", "romantic", "funny"):
        raise ValueError("Choose action, romantic, or funny.")

    assignments = [
        ("KAEL", f"Plan a Shadow Numan {scene_type} video: {concept}"),
        ("AIRA", f"Create thumbnail concept for: {concept}"),
        ("RAVEN", f"Prepare YouTube and Facebook title, description and hashtags for: {concept}"),
        ("ZYRON", f"Prepare performance analysis plan for: {concept}")
    ]

    created = []
    for agent, description in assignments:
        created.append(create_task(agent, description))

    return created

def weekly_meeting():
    tasks = load_tasks()

    return {
        "meeting": "Weekly MONARCH Team Meeting",
        "participants": [
            "Numan",
            "SHADOW MONARCH",
            "AIRA",
            "KAEL",
            "RAVEN",
            "ZYRON"
        ],
        "total_tasks": len(tasks),
        "pending_tasks": sum(
            1 for task in tasks
            if task["status"] == "pending_approval"
        ),
        "agenda": [
            "Review completed work",
            "Discuss problems and delays",
            "Review video performance",
            "Plan next week's content",
            "MONARCH reports to Numan"
        ]
    }

def weekly_report():
    tasks = load_tasks()
    report = {
        "leader": MASTER_NAME,
        "report_title": "Weekly Team Performance Report",
        "total_tasks": len(tasks),
        "pending_approval": sum(
            1 for t in tasks if t["status"] == "pending_approval"
        ),
        "approved": sum(
            1 for t in tasks if t["status"] == "approved"
        ),
        "team": {}
    }

    for agent in AGENTS:
        agent_tasks = [t for t in tasks if t["agent"] == agent]
        report["team"][agent] = {
            "role": AGENTS[agent]["role"],
            "total": len(agent_tasks),
            "pending": sum(
                1 for t in agent_tasks
                if t["status"] == "pending_approval"
            ),
            "approved": sum(
                1 for t in agent_tasks if t["status"] == "approved"
            )
        }

    return report
