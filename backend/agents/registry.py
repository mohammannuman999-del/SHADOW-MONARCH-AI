AGENTS = {
    "AIRA": {
        "role": "Thumbnail Director",
        "job": "Plan thumbnail concepts and visual ideas."
    },
    "KAEL": {
        "role": "Video Director",
        "job": "Plan video scripts, scenes and editing workflow."
    },
    "RAVEN": {
        "role": "Publishing Manager",
        "job": "Prepare publishing schedules and approval requests."
    },
    "ZYRON": {
        "role": "Chief Analyst",
        "job": "Analyze available performance data and prepare reports."
    }
}


def list_agents():
    for name, agent in AGENTS.items():
        print(f"{name} | {agent['role']}")
        print(f"  {agent['job']}")
