-- 1. Data coverage
SELECT COUNT(*) AS total_rows,
       MIN(observed_at) AS first_reading,
       MAX(observed_at) AS last_reading
FROM weather_readings;

-- 2. Average temperature and humidity per city
SELECT city,
       ROUND(AVG(temperature_c), 1) AS avg_temp,
       ROUND(AVG(humidity_pct), 1) AS avg_humidity
FROM weather_readings
GROUP BY city
ORDER BY avg_temp DESC;

-- 3. Hottest and coolest reading per city
SELECT city,
       MAX(temperature_c) AS max_temp,
       MIN(temperature_c) AS min_temp
FROM weather_readings
GROUP BY city;

-- 4. Readings with rain per city
SELECT city, COUNT(*) AS rainy_readings
FROM weather_readings
WHERE precipitation_mm > 0
GROUP BY city;

-- 5. Average temperature by hour of day
SELECT strftime('%H', observed_at) AS hour,
       ROUND(AVG(temperature_c), 1) AS avg_temp
FROM weather_readings
GROUP BY hour
ORDER BY hour;