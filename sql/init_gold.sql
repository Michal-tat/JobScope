CREATE SCHEMA IF NOT EXISTS gold;

CREATE TABLE IF NOT EXISTS gold.jobs_analysis (
    job_id        BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title         TEXT,
    company       TEXT,
    location      TEXT,
    link          TEXT,
    first_seen_at TEXT
);