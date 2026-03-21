#!/usr/bin/env python3
import json
import os
import time
import traceback
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse

PORT = 5000
EVENT_LOG = "events.log"

def ensure_files():
    if not os.path.exists(EVENT_LOG):
        open(EVENT_LOG, "a").close()

def append_events_log(events):
    try:
        ensure_files()
        with open(EVENT_LOG, "a", encoding="utf-8") as f:
            for ev in events:
                record = {"server_ts": int(time.time()), "event": ev}
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
        return True
    except Exception as e:
        print("Failed to write events:", e)
        return False

class Handler(SimpleHTTPRequestHandler):
    def _send_json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            parsed = urlparse(self.path)
            path = parsed.path
            length = int(self.headers.get("Content-Length", 0) or 0)
            body = self.rfile.read(length) if length > 0 else b""
            try:
                data = json.loads(body) if body else {}
            except:
                self._send_json({"ok": False, "message": "Invalid JSON"}, 400)
                return

            if path == "/log":
                events = data.get("events")
                if not isinstance(events, list):
                    self._send_json({"ok": False, "message": "No events"}, 400)
                    return
                ok = append_events_log(events)
                if ok:
                    self._send_json({"ok": True})
                else:
                    self._send_json({"ok": False, "message": "Log write failed"}, 500)
                return

            self._send_json({"ok": False, "message": "Not found"}, 404)
        except Exception as e:
            print("Unhandled exception in do_POST:", e)
            traceback.print_exc()
            try:
                self._send_json({"ok": False, "message": "Internal server error"}, 500)
            except:
                pass

    def do_GET(self):
        try:
            parsed = urlparse(self.path)
            path = parsed.path
            if path == "/login.html":
                self.send_response(204)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
        except Exception:
            pass
        return super().do_GET()

if __name__ == "__main__":
    ensure_files()
    print(f"Server running on http://127.0.0.1:{PORT}")
    httpd = HTTPServer(("0.0.0.0", PORT), Handler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        httpd.server_close()
        print("Server stopped")
