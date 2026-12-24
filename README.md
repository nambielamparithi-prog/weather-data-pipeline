# Weather Data Pipeline

An automated ETL pipeline that collects live weather data for six Indian
cities from the Open-Meteo API, stores it in a SQLite database, and
analyzes it with SQL.

## How it works
Open-Meteo API -> Python (requests, pandas) -> SQLite -> SQL analysis

1. **Extract:** fetches current temperature, humidity, rainfall and wind
   speed for Chennai, Mumbai, Delhi, Bengaluru, Kolkata and Hyderabad.
2. **Transform:** cleans the data with pandas (types, nulls, duplicates).
3. **Load:** inserts into SQLite; a UNIQUE (city, observed_at) rule prevents
   duplicate readings.
4. **Schedule:** Windows Task Scheduler runs the pipeline every hour.

## Features
- Retries failed API requests (3 attempts with increasing delay)
- One failing city does not stop the others
- Logging to data/pipeline.log, with exit codes for the scheduler
- Safe to re-run: duplicates are ignored

## Project structure
src/fetch_weather.py   API calls and cleaning
src/database.py        SQLite storage
src/pipeline.py        entry point with logging
sql/schema.sql         table definition
sql/analysis.sql       analysis queries
run_pipeline.bat       launcher used by Task Scheduler

## Setup
1. Clone the repo and create a virtual environment: `python -m venv venv`
2. Activate it: `venv\Scripts\activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run once: `python src/pipeline.py`
5. To schedule, create a Windows Task Scheduler task that runs
   `run_pipeline.bat` every hour.

## Data source
Weather data from [Open-Meteo](https://open-meteo.com/).

## Findings
(add after Step 7)

## Limitations
The pipeline runs on a laptop, so data has gaps when the laptop is off.

## Author
Elamparithi | [GitHub](https://github.com/nambielamparithi-prog)