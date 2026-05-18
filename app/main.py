from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os


APP_NAME = os.getenv("APP_NAME", "Test Folder DevOps Lab")


class RequestHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send_json(200, {"status": "ok"})
            return

        self._send_json(
            200,
            {
                "app": APP_NAME,
                "message": "DevOps starter project is running.",
                "endpoints": ["/", "/health"],
            },
        )


def create_server():
    port = int(os.getenv("PORT", "8000"))
    return HTTPServer(("0.0.0.0", port), RequestHandler)


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    server = create_server()
    print(f"{APP_NAME} listening on port {port}")
    server.serve_forever()
