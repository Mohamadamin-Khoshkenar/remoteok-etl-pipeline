CREATE TABLE IF NOT EXISTS jobs (
    job_id BIGINT PRIMARY KEY,
    title TEXT NOT NULL,
    company TEXT NOT NULL,
    salary TEXT,
    locations TEXT[],
    tags TEXT[],
    salary_min INTEGER,
    salary_max INTEGER,
    currency VARCHAR(3),
    scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
