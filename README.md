# RemoteOK Job Market ETL Pipeline

An end-to-end Python ETL pipeline that scrapes job listings from RemoteOK, cleans and normalizes the data, exports a CSV file, and can load records into PostgreSQL.

## Pipeline

1. **Extract** job listings with Selenium.
2. **Transform** locations, titles, tags, salary ranges, currencies, and missing values with Pandas.
3. **Load** cleaned data into CSV or PostgreSQL.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python src/main.py
```

The CSV output is written to `data/remoteok_jobs_clean.csv`.

## PostgreSQL

Create a database named `remoteok_etl`, run `sql/schema.sql`, set `PGPASSWORD`, and use the loader from `src/database.py` with the cleaned DataFrame.

## Skills demonstrated

Python, Selenium, Pandas, regular expressions, ETL design, data cleaning, PostgreSQL, SQL schema design, duplicate handling, and environment-based configuration.
