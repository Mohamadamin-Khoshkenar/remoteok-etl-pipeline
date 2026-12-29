"""PostgreSQL loading utilities."""
from __future__ import annotations
import os
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values


def load_to_postgres(df: pd.DataFrame) -> int:
    conn = psycopg2.connect(
        host=os.getenv("PGHOST", "localhost"), port=os.getenv("PGPORT", "5432"),
        dbname=os.getenv("PGDATABASE", "remoteok_etl"), user=os.getenv("PGUSER", "postgres"),
        password=os.environ["PGPASSWORD"],
    )
    try:
        with conn.cursor() as cur:
            rows = [tuple(row) for row in df[["job_id", "title", "company", "salary", "locations", "tags", "salary_min", "salary_max", "currency"]].itertuples(index=False, name=None)]
            execute_values(cur, """INSERT INTO jobs (job_id,title,company,salary,locations,tags,salary_min,salary_max,currency) VALUES %s ON CONFLICT (job_id) DO NOTHING""", rows)
        conn.commit()
        return len(rows)
    finally:
        conn.close()
