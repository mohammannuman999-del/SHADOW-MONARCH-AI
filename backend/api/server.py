import json
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

from backend.agents.registry import AGENTS
from backend.core.task_manager import (
    create_task, load_tasks, approve_task
)
from backend.core.monarch import weekly_report, weekly_meeting

ROOT = Path(__file__).resolve().parents[2]
FRONTEND = ROOT / "frontend"

class MonarchHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND), **kwargs)

    def send_json(self, data, status=200):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path

        if path == "/api/agents":
            return self.send_json(AGENTS)

        if path == "/api/tasks":
            return self.send_json(load_tasks())

        if path == "/api/report":
            return self.send_json(weekly_report())

        if path == "/api/meeting":
            return self.send_json(weekly_meeting())

        return super().do_GET()

    def do_POST(self):
        path = urlparse(self.path).path
        length = int(self.headers.get("Content-Length", 0))

        try:
            data = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            return self.send_json({"error": "Invalid JSON"}, 400)

        if path == "/api/tasks":
            agent = str(data.get("agent", "")).upper()
            description = str(data.get("description", "")).strip()

            if agent not in AGENTS or not description:
                return self.send_json(
                    {"error": "Valid agent and description required"}, 400
                )

            task = create_task(agent, description)
            return self.send_json(task, 201)

        if path.startswith("/api/tasks/") and path.endswith("/approve"):
            try:
                task_id = int(path.split("/")[-2])
            except ValueError:
                return self.send_json({"error": "Invalid task ID"}, 400)

            if approve_task(task_id):
                return self.send_json({"approved": True})

            return self.send_json({"error": "Task not found or not pending"}, 404)

        return self.send_json({"error": "Not found"}, 404)

if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8080), MonarchHandler)
    print("MONARCH SERVER: http://127.0.0.1:8080")
    server.serve_forever()
