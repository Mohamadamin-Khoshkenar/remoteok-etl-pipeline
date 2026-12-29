"""Run the RemoteOK ETL pipeline."""
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent))
from scraper import create_driver, scrape_jobs
from cleaner import clean_dataframe


def main() -> None:
    driver = create_driver()
    try:
        records = scrape_jobs(driver)
    finally:
        driver.quit()
    df = clean_dataframe(records)
    output = Path(__file__).parents[1] / "data"
    output.mkdir(exist_ok=True)
    df.to_csv(output / "remoteok_jobs_clean.csv", index=False, encoding="utf-8-sig")
    print(f"Saved {len(df)} cleaned job records.")


if __name__ == "__main__":
    main()
