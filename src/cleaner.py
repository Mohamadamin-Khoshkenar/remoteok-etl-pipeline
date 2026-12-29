"""Cleaning and normalization functions for scraped job data."""
from __future__ import annotations
import re
from typing import Any
import pandas as pd


def parse_salary(value: Any) -> tuple[int | None, int | None]:
    if pd.isna(value):
        return None, None
    numbers = re.findall(r"\$(\d+)k", str(value))
    if len(numbers) == 2:
        return int(numbers[0]) * 1000, int(numbers[1]) * 1000
    return None, None


def clean_locations(values: list[str]) -> list[str]:
    excluded = ("part time", "full time", "contractor", "upgrade to premium")
    result = []
    for value in values or []:
        value = re.sub(r"^[^\w]+", "", str(value)).strip()
        if value and not any(item in value.lower() for item in excluded):
            result.append(value)
    return list(dict.fromkeys(result))


def clean_tags(values: list[str]) -> list[str]:
    return list(dict.fromkeys(str(x).strip() for x in (values or []) if str(x).strip()))


def clean_title(value: Any) -> str | None:
    if pd.isna(value):
        return None
    return re.sub(r"[^\w\s&/-]+$", "", str(value).replace("VERIFIED", "").strip())


def clean_dataframe(records: list[dict[str, Any]]) -> pd.DataFrame:
    df = pd.DataFrame(records)
    if df.empty:
        return df
    df["locations"] = df["locations"].apply(clean_locations)
    df["tags"] = df["tags"].apply(clean_tags)
    df["title"] = df["title"].apply(clean_title)
    parsed = df["salary"].apply(parse_salary)
    df["salary_min"] = parsed.str[0].astype("Int64")
    df["salary_max"] = parsed.str[1].astype("Int64")
    df["currency"] = df["salary"].apply(lambda x: "USD" if pd.notna(x) and "$" in str(x) else None).astype("string")
    return df
