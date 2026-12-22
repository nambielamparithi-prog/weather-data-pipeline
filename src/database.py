import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "weather.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"

INSERT_SQL = """
INSERT OR IGNORE INTO weather_readings
(city, observed_at, temperature_c, humidity_pct,
 precipitation_mm, wind_speed_kmh, fetched_at)
VALUES
(:city, :observed_at, :temperature_c, :humidity_pct,
 :precipitation_mm, :wind_speed_kmh, :fetched_at)
"""


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    """Create the table if it does not exist yet."""
    with get_connection() as conn:
        conn.executescript(SCHEMA_PATH.read_text())


def save_to_db(df):
    """Insert rows; rows that already exist are skipped. Returns new rows added."""
    rows = df.copy()
    rows["observed_at"] = rows["observed_at"].dt.strftime("%Y-%m-%d %H:%M:%S")
    rows["fetched_at"] = rows["fetched_at"].dt.strftime("%Y-%m-%d %H:%M:%S")
    records = rows.to_dict("records")

    with get_connection() as conn:
        cursor = conn.executemany(INSERT_SQL, records)
        return cursor.rowcount