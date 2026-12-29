"""RemoteOK job listing scraper."""
from __future__ import annotations

import time
from typing import Any
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver


def create_driver(headless: bool = True) -> WebDriver:
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    return webdriver.Chrome(options=options)


def scrape_jobs(driver: WebDriver, max_scrolls: int = 20, wait_seconds: int = 2) -> list[dict[str, Any]]:
    driver.get("https://remoteok.com/")
    time.sleep(wait_seconds)
    try:
        popup = driver.find_element(By.ID, "premium-popup-close")
        popup.click()
    except Exception:
        pass

    last_count = 0
    stable_rounds = 0
    for _ in range(max_scrolls):
        jobs = driver.find_elements(By.CSS_SELECTOR, "tr.job[data-id]")
        if jobs:
            driver.execute_script("arguments[0].scrollIntoView({block: 'end'});", jobs[-1])
        time.sleep(wait_seconds)
        current = len(driver.find_elements(By.CSS_SELECTOR, "tr.job[data-id]"))
        if current == last_count:
            stable_rounds += 1
        else:
            stable_rounds = 0
            last_count = current
        if stable_rounds >= 3:
            break

    rows = []
    seen = set()
    for element in driver.find_elements(By.CSS_SELECTOR, "tr.job[data-id]"):
        job_id = element.get_attribute("data-id")
        if not job_id or job_id in seen:
            continue
        seen.add(job_id)
        company_position = element.find_element(By.XPATH, ".//td[contains(@class,'company') and contains(@class,'position')]")
        lines = company_position.text.splitlines()
        salary_nodes = element.find_elements(By.XPATH, ".//div[contains(@class,'salary')]")
        locations = [x.text.strip() for x in element.find_elements(By.XPATH, ".//div[contains(@class,'location')]")]
        tags = [x.text.strip() for x in element.find_elements(By.XPATH, ".//td[@class='tags']/a")]
        rows.append({
            "job_id": job_id,
            "title": lines[0].strip() if lines else None,
            "company": element.get_attribute("data-company"),
            "salary": salary_nodes[0].get_attribute("textContent").strip() if salary_nodes else None,
            "locations": locations,
            "tags": tags,
        })
    return rows
