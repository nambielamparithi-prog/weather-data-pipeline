from fetch_weather import collect_all_cities, clean_data
from database import init_db, save_to_db


def run():
    init_db()
    raw = collect_all_cities()
    df = clean_data(raw)
    inserted = save_to_db(df)
    print(f"Fetched {len(df)} rows, inserted {inserted} new rows.")


if __name__ == "__main__":
    run()