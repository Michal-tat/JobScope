import os
from dotenv import load_dotenv
import psycopg
import json

load_dotenv()

user = os.getenv("POSTGRES_USER")
password = os.getenv("POSTGRES_PASSWORD")
db_name = os.getenv("POSTGRES_DB")
host = os.getenv("POSTGRES_HOST")
port = os.getenv("POSTGRES_PORT")

with open("data/raw.json", "r", encoding="utf-8") as file:
    data = json.load(file)


# rows from .json file for silver.jobs table
rows_jobs = [
    (
        job["title"],
        job.get("company"),
        job["location"],
        job["link"]
    )
    for job in data["jobs"]
]
    
with psycopg.connect(f"dbname={db_name} user={user} password={password} port={port} host={host}") as conn:
    with conn.cursor() as cur:

        cur.execute("TRUNCATE silver.jobs CASCADE;")

        cur.executemany(
            """
            INSERT INTO silver.jobs (title, company, location, link)
            VALUES (%s, %s, %s, %s)
            """,
            (rows_jobs)
        )
        cur.execute("SELECT * FROM silver.jobs;")
        res = cur.fetchall()

        for row in res[:6]:
            print(row[1])

    conn.commit()

    print("data loaded into postgreSQL database")