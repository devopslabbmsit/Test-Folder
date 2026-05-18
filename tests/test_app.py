import json
import threading
import time
import urllib.request

from app.main import create_server


def test_health_endpoint(monkeypatch):
    monkeypatch.setenv("PORT", "8765")
    server = create_server()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    time.sleep(0.1)

    try:
        with urllib.request.urlopen("http://127.0.0.1:8765/health", timeout=2) as response:
            payload = json.loads(response.read().decode("utf-8"))

        assert response.status == 200
        assert payload == {"status": "ok"}
    finally:
        server.shutdown()
        server.server_close()
