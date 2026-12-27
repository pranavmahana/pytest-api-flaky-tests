"""A small local users API, so the tests need no external service."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
import requests


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body=None):
        data = json.dumps(body).encode() if body is not None else b""
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path != "/users":
            return self._send(404)
        try:
            name = json.loads(raw)["name"]
        except (ValueError, KeyError, TypeError):
            return self._send(400, {"error": "name is required"})
        if not isinstance(name, str) or not 1 <= len(name) <= 50:
            return self._send(400, {"error": "name must be 1-50 characters"})
        uid = len(self.server.users) + 1
        self.server.users[uid] = {"id": uid, "name": name}
        self._send(201, self.server.users[uid])

    def do_GET(self):
        key = self.path.rsplit("/", 1)[-1]
        user = self.server.users.get(int(key)) if key.isdigit() else None
        self._send(200, user) if user else self._send(404)

    def log_message(self, *args):
        pass


@pytest.fixture
def base_url():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.users = {}
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    server.server_close()


@pytest.fixture
def api():
    with requests.Session() as session:
        yield session
