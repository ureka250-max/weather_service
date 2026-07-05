import base64
import json
import os
import sys
from datetime import datetime
from http.server import BaseHTTPRequestHandler
from io import BytesIO
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import urlopen


PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from open_meteo_today import get_today_hourly_weather


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"


def geocode_location(location: str) -> dict[str, object]:
    params = {
        "name": location,
        "count": 1,
        "language": "ko",
        "format": "json",
    }
    url = f"{GEOCODING_URL}?{urlencode(params)}"

    with urlopen(url, timeout=10) as response:
        data = json.load(response)

    results = data.get("results", [])
    if not results:
        raise ValueError(f"Cannot find location: {location}")

    result = results[0]
    return {
        "name": result.get("name", location),
        "country": result.get("country", ""),
        "admin1": result.get("admin1", ""),
        "latitude": result["latitude"],
        "longitude": result["longitude"],
        "timezone": result.get("timezone", "auto"),
    }


def create_temperature_chart(weather: list[dict[str, object]]) -> str:
    times = [datetime.fromisoformat(str(item["time"])) for item in weather]
    temperatures = [float(item["temperature_c"]) for item in weather]

    fig, ax = plt.subplots(figsize=(11, 5.5))
    ax.plot(times, temperatures, marker="o", linewidth=2.2, color="#d1495b")
    ax.fill_between(
        times,
        temperatures,
        min(temperatures) - 0.5,
        color="#d1495b",
        alpha=0.08,
    )
    ax.set_title("Today's Hourly Temperature")
    ax.set_xlabel("Time")
    ax.set_ylabel("Temperature (C)")
    ax.grid(True, linestyle="--", alpha=0.35)

    fig.autofmt_xdate()
    fig.tight_layout()

    image_buffer = BytesIO()
    fig.savefig(image_buffer, format="png", dpi=150)
    plt.close(fig)

    image_buffer.seek(0)
    return base64.b64encode(image_buffer.read()).decode("ascii")


def build_weather_response(location: str) -> dict[str, object]:
    place = geocode_location(location)
    weather = get_today_hourly_weather(
        latitude=float(place["latitude"]),
        longitude=float(place["longitude"]),
        timezone=str(place["timezone"]),
    )

    temperatures = [float(item["temperature_c"]) for item in weather]
    return {
        "place": place,
        "weather": weather,
        "chart_base64": create_temperature_chart(weather),
        "min_temp": min(temperatures),
        "max_temp": max(temperatures),
        "avg_temp": sum(temperatures) / len(temperatures),
    }


class handler(BaseHTTPRequestHandler):
    def send_json(self, status_code: int, payload: dict[str, object]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        query = parse_qs(urlparse(self.path).query)
        location = query.get("location", ["Seoul"])[0].strip() or "Seoul"

        try:
            payload = build_weather_response(location)
        except Exception as exc:
            self.send_json(500, {"error": str(exc)})
            return

        self.send_json(200, payload)
