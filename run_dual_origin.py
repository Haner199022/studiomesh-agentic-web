#!/usr/bin/env python3
"""Launch both independent origins simultaneously for live Dual-Origin Open Agentic Web testing:
- Origin A (Caller Site): http://localhost:8090
- Origin B (Peer Provider): http://localhost:8091
"""
import functools
import http.server
import os
import socketserver
import threading
import time

BASE = os.path.dirname(os.path.abspath(__file__))

class CORSHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

def start_server(directory: str, port: int, label: str):
    handler = functools.partial(CORSHandler, directory=directory)
    httpd = ReusableTCPServer(("127.0.0.1", port), handler)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    print(f"[{label}] http://localhost:{port}  (dir={directory}, CORS=*)")
    return httpd

if __name__ == "__main__":
    s_a = start_server(os.path.join(BASE, "site-a-director"), 8090, "ORIGIN A · CALLER")
    s_b = start_server(os.path.join(BASE, "site-b-pricing-peer"), 8091, "ORIGIN B · PEER  ")
    print("\nOpen http://localhost:8090 in your browser to test live cross-origin peer collaboration.")
    print("Press Ctrl+C to stop both servers.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        s_a.shutdown()
        s_b.shutdown()
        print("\nStopped both origins.")
