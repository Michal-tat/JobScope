CREATE SCHEMA IF NOT EXISTS silver;

CREATE TABLE IF NOT EXISTS silver.jobs (
    job_id        BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title         TEXT,
    company       TEXT,
    location      TEXT,
    link          TEXT,
    first_seen_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS silver.job_observations (
    observation_id BIGSERIAL PRIMARY KEY,
    job_id         BIGINT NOT NULL REFERENCES silver.jobs(job_id),
    observed_date  DATE NOT NULL,
    search_term    TEXT NOT NULL,
    fetched_at     TIMESTAMPTZ NOT NULL,
    salary         TEXT,
    snippet        TEXT,
    UNIQUE (job_id, observed_date, search_term)
);