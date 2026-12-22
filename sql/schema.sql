CREATE TABLE IF NOT EXISTS weather_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city TEXT NOT NULL,
    observed_at TEXT NOT NULL,
    temperature_c REAL,
    humidity_pct INTEGER,
    precipitation_mm REAL,
    wind_speed_kmh REAL,
    fetched_at TEXT NOT NULL,
    UNIQUE (city, observed_at)
);