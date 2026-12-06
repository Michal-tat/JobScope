import os
from dotenv import load_dotenv
import psycopg

load_dotenv()

user = os.getenv("POSTGRES_USER")
password = os.getenv("POSTGRES_PASSWORD")
db_name = os.getenv("POSTGRES_DB")
host = os.getenv("POSTGRES_HOST")
port = os.getenv("POSTGRES_PORT")

with psycopg.connect(f"dbname={db_name} user={user} password={password} port={port} host={host}") as conn:
    with conn.cursor() as cur:
        # cur.execute("SELECT * FROM silver.jobs;")
        # # cur.execute("SELECT * FROM silver.job_observations;")
        # cols = [col.name for col in cur.description]
        # print(cols)
        cur.execute(
            """
            INSERT INTO silver.jobs (job_id, title, company, location, link)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (job_id) DO NOTHING
            """,
            ("1", "Trainee Data Engineer", "Test Company", "Remote", "xyz.xyz")
        )
    conn.commit()