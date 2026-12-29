# India Air Quality Analysis using SQL

## Problem
Which cities have the highest PM2.5 readings, and how does Hyderabad compare?

## Data
[Real time Air Quality Index from various locations](https://data.gov.in/resource/real-time-air-quality-index-various-locations), data.gov.in (3,962 rows, 11 columns), downloaded 28 December 2026, 1:00 pm.

## Tools
Python, pandas, SQLite (SQL)

## Approach
Loaded the Excel file with pandas, stored it in SQLite, and used COUNT, AVG, WHERE, GROUP BY, ORDER BY and LIMIT.

## Results
1. Sasaram had the highest PM2.5 average (342), but from only 1 station. Delhi's 302, from 56 stations, is more reliable.
2. Delhi's average was about 5 times Hyderabad's (302 vs 58.7).
3. In Hyderabad, Zoo Park was highest (94). Ramachandrapuram and Nacharam were lowest (40).

## Limitations
- 369 rows (9.3%) have no average reading, including Kompally's PM2.5.
- This is a single snapshot, so it cannot show trends.
- Cities with very few stations may not represent the whole city.

## Improvements
Collect data over several weeks and compare cities only if they have enough stations.
