import logging
import sys
from pathlib import Path

from fetch_weather import collect_all_cities, clean_data
from database import init_db, save_to_db

LOG_PATH = Path(__file__).resolve().parent.parent / "data" / "pipeline.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[logging.FileHandler(LOG_PATH), logging.StreamHandler()],
)
logger = logging.getLogger(__name__)


def run():
    logger.info("Pipeline started")
    init_db()

    raw = collect_all_cities()
    if raw.empty:
        logger.error("No data fetched from any city")
        return False

    df = clean_data(raw)
    inserted = save_to_db(df)
    logger.info("Fetched %s rows, inserted %s new rows", len(df), inserted)
    return True


if __name__ == "__main__":
    success = run()
    sys.exit(0 if success else 1)