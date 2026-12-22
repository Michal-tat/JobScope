# JobScope 🔍

JobScope is ELT project that gets data from Jooble API, loads them into postgresql, transforms them in pyspark, and shows them in metabase. Based on medallion architecture. Everything dockerized.

## Current goal

The ETL pipeline runs end to end with Docker Compose.  
The next step is improving the SQL and data layer

## Stack

Right now:
PostgreSQL, Pyspark, Metabase, Docker, REST API 

Planned:
Airflow, Medallion Architecture

## How to run
1. Make sure docker engine in running.
2. Clone the repository and open its folder.
3. Copy `.env.example` to `.env`, set your passwords and your [Jooble API key](https://jooble.org/api/about).
4. Run `docker compose up --build`.
5. Additionally, you can open Metabase dashboards at http://localhost:3000.