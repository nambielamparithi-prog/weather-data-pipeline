import requests
import pandas as pd

URL = "https://api.open-meteo.com/v1/forecast"

CITIES = {
    "Chennai": (13.08, 80.27),
    "Mumbai": (19.08, 72.88),
    "Delhi": (28.61, 77.21),
    "Bengaluru": (12.97, 77.59),
    "Kolkata": (22.57, 88.36),
    "Hyderabad": (17.39, 78.49),
}


def fetch_current_weather(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": "Asia/Kolkata",
    }
    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def collect_all_cities():
    rows = []
    for city, (lat, lon) in CITIES.items():
        try:
            data = fetch_current_weather(lat, lon)
            c = data["current"]
            rows.append({
                "city": city,
                "observed_at": c["time"],
                "temperature_c": c["temperature_2m"],
                "humidity_pct": c["relative_humidity_2m"],
                "precipitation_mm": c["precipitation"],
                "wind_speed_kmh": c["wind_speed_10m"],
            })
        except (requests.RequestException, KeyError) as error:
            print(f"Failed for {city}: {error}")
    return pd.DataFrame(rows)


def clean_data(df):
    df = df.copy()
    df["observed_at"] = pd.to_datetime(df["observed_at"])
    df["fetched_at"] = pd.Timestamp.now().floor("s")
    df = df.dropna()
    df = df.drop_duplicates(subset=["city", "observed_at"])
    return df


if __name__ == "__main__":
    raw = collect_all_cities()
    df = clean_data(raw)
    print(df)
    print(df.dtypes)