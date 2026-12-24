import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "weather.db"
CHART_DIR = BASE_DIR / "images"
CHART_DIR.mkdir(exist_ok=True)


def load_data():
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(
            "SELECT * FROM weather_readings",
            conn,
            parse_dates=["observed_at", "fetched_at"],
        )


def chart_avg_temp(df):
    avg = df.groupby("city")["temperature_c"].mean().sort_values()
    avg.plot(kind="barh")
    plt.title("Average Temperature by City")
    plt.xlabel("Temperature (°C)")
    plt.savefig(CHART_DIR / "avg_temp_by_city.png", dpi=150, bbox_inches="tight")
    plt.close()


def chart_temp_over_time(df):
    table = df.pivot_table(index="observed_at", columns="city", values="temperature_c")
    table.plot(figsize=(10, 5))
    plt.title("Temperature Over Time")
    plt.ylabel("Temperature (°C)")
    plt.savefig(CHART_DIR / "temp_over_time.png", dpi=150, bbox_inches="tight")
    plt.close()


def chart_hourly_pattern(df):
    df = df.copy()
    df["hour"] = df["observed_at"].dt.hour
    df.groupby("hour")["temperature_c"].mean().plot(marker="o")
    plt.title("Average Temperature by Hour of Day")
    plt.xlabel("Hour")
    plt.ylabel("Temperature (°C)")
    plt.savefig(CHART_DIR / "hourly_pattern.png", dpi=150, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    data = load_data()
    print(f"Loaded {len(data)} rows from {data['observed_at'].min()} to {data['observed_at'].max()}")
    chart_avg_temp(data)
    chart_temp_over_time(data)
    chart_hourly_pattern(data)
    print("Charts saved to images/")