#!/usr/bin/python3
"""Simple API built with the http.server module."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8000


class SimpleAPIHandler(BaseHTTPRequestHandler):
    """Handles GET requests for the simple API."""

    def send_json(self, status, data):
        """Sends a dictionary as a JSON response."""
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_text(self, status, text):
        """Sends a plain text response."""
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        """Routes GET requests to the matching endpoint."""
        if self.path == "/":
            self.send_text(200, "Hello, this is a simple API!")
        elif self.path == "/data":
            self.send_json(
                200, {"name": "John", "age": 30, "city": "New York"})
        elif self.path == "/status":
            self.send_text(200, "OK")
        elif self.path == "/info":
            self.send_json(200, {
                "version": "1.0",
                "description": "A simple API built with http.server"})
        else:
            self.send_text(404, "Endpoint not found")


if __name__ == "__main__":
    server = HTTPServer(("localhost", PORT), SimpleAPIHandler)
    print("Serving on http://localhost:{}".format(PORT))
    server.serve_forever()