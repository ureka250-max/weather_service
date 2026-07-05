import argparse
import json
from typing import Any
from urllib.parse import urlencode
from urllib.request import urlopen


OPEN_METEO_FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def get_today_hourly_weather(
    latitude: float,
    longitude: float,
    timezone: str = "Asia/Seoul",
) -> list[dict[str, Any]]:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": ",".join(
            [
                "temperature_2m",
                "relative_humidity_2m",
                "precipitation",
                "weather_code",
                "wind_speed_10m",
            ]
        ),
        "timezone": timezone,
        "forecast_days": 1,
    }

    url = f"{OPEN_METEO_FORECAST_URL}?{urlencode(params)}"

    with urlopen(url, timeout=10) as response:
        data = json.load(response)

    hourly = data["hourly"]

    return [
        {
            "time": time,
            "temperature_c": hourly["temperature_2m"][index],
            "humidity_percent": hourly["relative_humidity_2m"][index],
            "precipitation_mm": hourly["precipitation"][index],
            "weather_code": hourly["weather_code"][index],
            "wind_speed_kmh": hourly["wind_speed_10m"][index],
        }
        for index, time in enumerate(hourly["time"])
    ]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch today's hourly weather from the Open-Meteo API."
    )
    parser.add_argument("--latitude", type=float, default=37.5665, help="Latitude")
    parser.add_argument("--longitude", type=float, default=126.9780, help="Longitude")
    parser.add_argument("--timezone", default="Asia/Seoul", help="Timezone")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    weather = get_today_hourly_weather(
        latitude=args.latitude,
        longitude=args.longitude,
        timezone=args.timezone,
    )

    for item in weather:
        print(
            f"{item['time']} | "
            f"temp: {item['temperature_c']} C | "
            f"humidity: {item['humidity_percent']}% | "
            f"precipitation: {item['precipitation_mm']} mm | "
            f"wind: {item['wind_speed_kmh']} km/h | "
            f"weather_code: {item['weather_code']}"
        )


if __name__ == "__main__":
    main()
