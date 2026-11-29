#!/usr/bin/env python3
import json, os, sys, http.server, urllib.parse
from pathlib import Path
from datetime import datetime, timezone

GUARDIAN_DATA = Path.home() / "dev/guardian/data"
GUARDIAN_REPORTS = Path.home() / "dev/guardian/reports"
PORT = 8765

class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args): pass
    def _j(self, data, status=200):
        body = json.dumps(data, indent=2).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-API-Key")
        self.end_headers()
    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path.rstrip("/")
        if path in ("", "/"):
            self._j({"service":"Guardian API","version":"1.0.0","endpoints":["/latest","/briefing","/earthquakes","/volcanoes","/space-weather","/asteroids","/tsunami","/health","/status"],"description":"Automated global risk monitoring data from public feeds"})
        elif path == "/status":
            self._j({"status":"operational","timestamp":datetime.now(timezone.utc).isoformat()})
        elif path == "/health":
            self._j({"status":"ok","timestamp":datetime.now(timezone.utc).isoformat()})
        elif path == "/briefing":
            briefings = sorted(GUARDIAN_REPORTS.glob("briefing_*.md"), reverse=True)
            if briefings:
                content = briefings[0].read_text()
                self.send_response(200)
                self.send_header("Content-Type","text/markdown")
                self.send_header("Access-Control-Allow-Origin","*")
                self.end_headers()
                self.wfile.write(content.encode())
            else:
                self._j({"error":"No briefings found"},404)
        elif path in ("/latest","/earthquakes","/volcanoes","/space-weather","/asteroids","/tsunami"):
            snapshots = sorted(GUARDIAN_DATA.glob("snapshot_*.json"), reverse=True)
            if snapshots:
                try:
                    data = json.loads(snapshots[0].read_text())
                    if path == "/latest":
                        self._j({"file":snapshots[0].name,"data":data})
                    else:
                        key = path.lstrip("/")
                        result = data.get(key, data.get(key.replace("-","_"), []))
                        self._j({"count":len(result) if isinstance(result,list) else 1,"data":result})
                except Exception as e:
                    self._j({"error":str(e)},500)
            else:
                self._j({"error":"No data"},404)
        else:
            self._j({"error":"Not found","path":path},404)

def main():
    server = http.server.HTTPServer(("0.0.0.0", PORT), H)
    print(f"Guardian API running on port {PORT}")
    server.serve_forever()

if __name__ == "__main__":
    main()
