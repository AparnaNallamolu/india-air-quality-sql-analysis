import sqlite3
import pandas as pd

# Load the raw data (pandas reads "NA" as missing)
df = pd.read_excel("aqi_raw.xlsx")
conn = sqlite3.connect("project.db")
df.to_sql("data", conn, index=False, if_exists="replace")

queries = {
    "Q1: Rows with no average reading": """
        SELECT COUNT(*) AS missing
        FROM data
        WHERE pollutant_avg IS NULL
    """,
    "Q2: Top 5 cities by average PM2.5": """
        SELECT city,
               AVG(pollutant_avg) AS avg_pm25,
               COUNT(pollutant_avg) AS stations
        FROM data
        WHERE pollutant_id = 'PM2.5'
        GROUP BY city
        ORDER BY avg_pm25 DESC, city
        LIMIT 5
    """,
    "Q3: Hyderabad overall PM2.5": """
        SELECT AVG(pollutant_avg) AS avg_pm25,
               COUNT(pollutant_avg) AS stations
        FROM data
        WHERE pollutant_id = 'PM2.5' AND city = 'Hyderabad'
    """,
    "Q4: Hyderabad stations by PM2.5": """
        SELECT station,
               AVG(pollutant_avg) AS avg_pm25
        FROM data
        WHERE pollutant_id = 'PM2.5' AND city = 'Hyderabad'
        GROUP BY station
        ORDER BY avg_pm25 DESC
    """,
}

for title, query in queries.items():
    print(f"\n{title}")
    print(pd.read_sql(query, conn).to_string(index=False))

conn.close()
