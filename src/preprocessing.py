
from pathlib import Path
import pandas as pd
import re

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def normalize_text(series):
    """Normalize text without changing the original column."""
    return (
        series.astype("string")
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", " ", regex=True)
    )


def normalize_title(series):
    """Create a simplified title suitable for text analysis."""
    return (
        normalize_text(series)
        .str.replace(r"[^a-z0-9\s]", " ", regex=True)
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )


def preprocess_pakistan():
    print("\n" + "=" * 65)
    print("PAKISTAN DATA PREPROCESSING")
    print("=" * 65)

    path = PROCESSED_DIR / "pakistan_jobs_cleaned.csv"
    df = pd.read_csv(path, low_memory=False)

    # Standardized title
    df["job_title_clean"] = normalize_title(df["Job Name"])

    # Standardized categorical columns
    for column in ["Job Type", "Department", "City"]:
        df[f"{column.lower().replace(' ', '_')}_clean"] = normalize_text(
            df[column]
        )

    # Date features
    df["Date Posted"] = pd.to_datetime(
        df["Date Posted"], errors="coerce", utc=True
    )

    df["posting_year"] = df["Date Posted"].dt.year
    df["posting_month"] = df["Date Posted"].dt.month
    df["posting_day"] = df["Date Posted"].dt.day
    df["posting_weekday"] = df["Date Posted"].dt.dayofweek

    # Job description features
    df["jd_length"] = (
        df["JD"].fillna("").astype(str).str.len()
    )

    df["jd_word_count"] = (
        df["JD"].fillna("").astype(str).str.split().str.len()
    )

    # Dataset identifier
    df["dataset_source"] = "pakistan"

    output = PROCESSED_DIR / "pakistan_jobs_preprocessed.csv"
    df.to_csv(output, index=False)

    print(f"Rows: {len(df):,}")
    print(f"Columns after preprocessing: {len(df.columns)}")
    print("New features:")
    print(" - job_title_clean")
    print(" - job_type_clean")
    print(" - department_clean")
    print(" - city_clean")
    print(" - posting_year/month/day/weekday")
    print(" - jd_length")
    print(" - jd_word_count")
    print(f"\nSaved: {output}")


def preprocess_global():
    print("\n" + "=" * 65)
    print("GLOBAL DATA PREPROCESSING")
    print("=" * 65)

    path = PROCESSED_DIR / "global_jobs_cleaned.csv"
    df = pd.read_csv(path, low_memory=False)

    # Standardized title
    df["job_title_clean"] = normalize_title(df["title"])

    # Standardized categorical columns
    for column in [
        "company_name",
        "department",
        "employment_type",
        "workplace_type",
        "city",
        "region",
        "country_code",
        "salary_currency",
        "salary_period",
    ]:
        df[f"{column}_clean"] = normalize_text(df[column])

    # Date features
    df["posted_at"] = pd.to_datetime(
        df["posted_at"], errors="coerce", utc=True
    )

    df["posting_year"] = df["posted_at"].dt.year
    df["posting_month"] = df["posted_at"].dt.month
    df["posting_day"] = df["posted_at"].dt.day
    df["posting_weekday"] = df["posted_at"].dt.dayofweek

    # Salary range feature
    df["salary_range"] = (
        df["salary_max"] - df["salary_min"]
    )

    # Dataset identifier
    df["dataset_source"] = "global"

    output = PROCESSED_DIR / "global_jobs_preprocessed.csv"
    df.to_csv(output, index=False)

    print(f"Rows: {len(df):,}")
    print(f"Columns after preprocessing: {len(df.columns)}")
    print("New features:")
    print(" - job_title_clean")
    print(" - categorical *_clean columns")
    print(" - posting_year/month/day/weekday")
    print(" - salary_range")
    print(f"\nSaved: {output}")


def main():
    preprocess_pakistan()
    preprocess_global()

    print("\n" + "=" * 65)
    print("PREPROCESSING COMPLETED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()
