from http.server import BaseHTTPRequestHandler, HTTPServer
import os

VERSION = os.getenv("APP_VERSION", "v1.0.0")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"GitOps Web Running on Ubuntu 26.04 | Version: {VERSION}\n".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
