import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from api.weather import build_weather_response


PROJECT_ROOT = Path(__file__).resolve().parent


class WeatherRequestHandler(BaseHTTPRequestHandler):
    def send_bytes(self, status_code: int, body: bytes, content_type: str) -> None:
        self.send_response(status_code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status_code: int, payload: dict[str, object]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_bytes(status_code, body, "application/json; charset=utf-8")

    def serve_index(self) -> None:
        index_path = PROJECT_ROOT / "index.html"
        body = index_path.read_bytes()
        self.send_bytes(200, body, "text/html; charset=utf-8")

    def serve_weather_api(self) -> None:
        query = parse_qs(urlparse(self.path).query)
        location = query.get("location", ["Seoul"])[0].strip() or "Seoul"

        try:
            payload = build_weather_response(location)
        except Exception as exc:
            self.send_json(500, {"error": str(exc)})
            return

        self.send_json(200, payload)

    def do_GET(self) -> None:
        parsed_url = urlparse(self.path)

        if parsed_url.path in {"/", "/index.html"}:
            self.serve_index()
            return

        if parsed_url.path == "/api/weather":
            self.serve_weather_api()
            return

        self.send_error(404)

    def log_message(self, format: str, *args: object) -> None:
        print(f"{self.address_string()} - {format % args}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the local weather web server.")
    parser.add_argument("--host", default="127.0.0.1", help="Server host")
    parser.add_argument("--port", type=int, default=8000, help="Server port")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    server = ThreadingHTTPServer((args.host, args.port), WeatherRequestHandler)
    print(f"Weather web page running at http://{args.host}:{args.port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
