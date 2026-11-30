# JobScope 🔍

JobScope aims to collect job listings for data-related roles across Poland using the Jooble API. The project is a work in progress; the current code includes a notebook that queries the API.

## Scope and Data

Initial searches cover Data Engineer, Data Analyst, Data Scientist, Analytics Engineer, and BI Developer roles, using both Polish and English search terms.

A listing is considered new when the pipeline observes it for the first time. The project is intended to keep daily observations; a listing missing from a later result does not by itself mean that it has expired.

## Planned Stack

Airflow, PostgreSQL, dbt/SQL, Metabase, and a medallion architecture (Bronze, Silver, and Gold data layers) are planned for future development and are not yet implemented.
