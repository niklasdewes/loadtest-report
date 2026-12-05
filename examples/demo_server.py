"""Kleiner Demo-Server als Lasttest-Ziel fuer perfdiff.

Nur Python-Standardbibliothek. Start:
    python3 demo_server.py            (Port 8080)
    python3 demo_server.py 9000       (anderer Port)

Endpoints:
    GET  /api/products   schnell, 20-60 ms
    GET  /api/search     mittel, 50-400 ms, gelegentliche Ausreisser (~1 s)
    POST /api/checkout   langsam, 200-800 ms, ca. 3 % HTTP 500

Unter Last wird der Server langsamer (Latenz steigt mit der Anzahl
gleichzeitiger Requests) - so sieht man im Report einen echten Effekt.
"""

import json
import random
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

_in_flight = 0
_lock = threading.Lock()


def _load_penalty() -> float:
    """Zusaetzliche Latenz in Sekunden, abhaengig von paralleler Last."""
    with _lock:
        return _in_flight * 0.008


class Handler(BaseHTTPRequestHandler):
    def _send(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _track(self, handler) -> None:
        global _in_flight
        with _lock:
            _in_flight += 1
        try:
            handler()
        finally:
            with _lock:
                _in_flight -= 1

    def do_GET(self) -> None:
        if self.path.startswith("/api/products"):
            self._track(self._products)
        elif self.path.startswith("/api/search"):
            self._track(self._search)
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self) -> None:
        if self.path.startswith("/api/checkout"):
            self._track(self._checkout)
        else:
            self._send(404, {"error": "not found"})

    def _products(self) -> None:
        time.sleep(random.uniform(0.02, 0.06) + _load_penalty())
        self._send(200, {"products": [{"id": i, "name": f"Produkt {i}"} for i in range(1, 21)]})

    def _search(self) -> None:
        delay = random.uniform(0.05, 0.4)
        if random.random() < 0.02:  # Ausreisser -> Tail Latency
            delay += 1.0
        time.sleep(delay + _load_penalty())
        self._send(200, {"results": random.randint(0, 50)})

    def _checkout(self) -> None:
        length = int(self.headers.get("Content-Length", 0))
        self.rfile.read(length)
        time.sleep(random.uniform(0.2, 0.8) + _load_penalty())
        if random.random() < 0.03:
            self._send(500, {"error": "payment service unavailable"})
        else:
            self._send(200, {"orderId": random.randint(10000, 99999)})

    def log_message(self, format, *args) -> None:  # noqa: A002
        pass  # Konsole ruhig halten


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Demo-Server laeuft auf http://127.0.0.1:{port}  (Strg+C zum Beenden)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nBeendet.")
