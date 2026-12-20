import json
from http.server import SimpleHTTPRequestHandler, HTTPServer
from probe import check_url
from triage import check_status
from state import should_alert

URLS = [
    "https://httpbin.org/status/200",
    "https://httpbin.org/status/500",
]

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/check":
            out = []
            for u in URLS:
                r = check_url(u)
                s = check_status(r)
                a = should_alert(u, s)
                out.append({"url": u, "status": s, "ms": r["ms"], "alert": a})
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(out).encode())
            return
        return super().do_GET()

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
