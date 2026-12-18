"""Stand-in buyer app: saves each callback from ONIX and replies ACK."""
import json
import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DATA = os.environ.get("INBOX_DIR", "/data")
ACK = {"message": {"ack": {"status": "ACK"}}}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        try:
            body = json.loads(raw)
            action = str(body["context"]["action"])
        except (ValueError, KeyError, TypeError):
            body, action = {"raw": raw.decode("utf-8", "replace")}, "unknown"
        safe = "".join(c for c in action if c.isalnum() or c == "_")[:40]
        name = f"{time.time_ns()}_{safe}.json"
        with open(os.path.join(DATA, name + ".tmp"), "w") as f:
            json.dump(body, f, indent=2)
        os.replace(os.path.join(DATA, name + ".tmp"), os.path.join(DATA, name))
        print(f"received {safe} on {self.path}")
        self._reply(ACK)

    def do_GET(self):
        self._reply({"status": "ok"})

    def _reply(self, payload):
        out = json.dumps(payload).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT", "3001"))), Handler).serve_forever()
