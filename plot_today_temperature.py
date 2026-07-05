import argparse
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt

from open_meteo_today import get_today_hourly_weather


def plot_today_temperature(
    latitude: float,
    longitude: float,
    timezone: str,
    output_path: Path,
) -> None:
    weather = get_today_hourly_weather(
        latitude=latitude,
        longitude=longitude,
        timezone=timezone,
    )

    times = [datetime.fromisoformat(item["time"]) for item in weather]
    temperatures = [item["temperature_c"] for item in weather]

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(times, temperatures, marker="o", linewidth=2, color="#d1495b")
    ax.set_title("Today's Hourly Temperature")
    ax.set_xlabel("Time")
    ax.set_ylabel("Temperature (C)")
    ax.grid(True, linestyle="--", alpha=0.35)

    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Plot today's hourly temperature from Open-Meteo."
    )
    parser.add_argument("--latitude", type=float, default=37.5665, help="Latitude")
    parser.add_argument("--longitude", type=float, default=126.9780, help="Longitude")
    parser.add_argument("--timezone", default="Asia/Seoul", help="Timezone")
    parser.add_argument(
        "--output",
        default="today_temperature.png",
        help="Output image path",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    plot_today_temperature(
        latitude=args.latitude,
        longitude=args.longitude,
        timezone=args.timezone,
        output_path=Path(args.output),
    )
    print(f"Saved graph to {args.output}")


if __name__ == "__main__":
    main()
