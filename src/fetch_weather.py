import requests

URL = "https://api.open-meteo.com/v1/forecast"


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


if __name__ == "__main__":
    data = fetch_current_weather(13.08, 80.27)
    current = data["current"]
    print("Time:", current["time"])
    print("Temperature:", current["temperature_2m"], "°C")
    print("Humidity:", current["relative_humidity_2m"], "%")