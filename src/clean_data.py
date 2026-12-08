
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_text_columns(df):
    """Remove unnecessary spaces and convert blank strings to missing values."""

    text_columns = df.select_dtypes(include=["object", "str"]).columns

    for column in text_columns:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )

        df[column] = df[column].replace("", pd.NA)

    return df


def clean_pakistan_dataset():
    print("\n" + "=" * 65)
    print("CLEANING PAKISTAN DATASET")
    print("=" * 65)

    file_path = RAW_DIR / "jobs_pakistan_2019_2021.csv"
    df = pd.read_csv(file_path, encoding="utf-8-sig")

    original_rows = len(df)

    # Clean text columns
    df = clean_text_columns(df)

    # Standardize Job Type
    df["Job Type"] = (
        df["Job Type"]
        .str.lower()
        .str.strip()
        .replace({
            "full time jobs": "Full Time",
            "full time job": "Full Time",
        })
    )

    # Convert posting dates
    df["Date Posted"] = pd.to_datetime(
        df["Date Posted"],
        errors="coerce",
        format="mixed",
        utc=True
    )

    # Remove exact duplicate rows
    duplicates = df.duplicated().sum()
    df = df.drop_duplicates().copy()

    # Save cleaned dataset
    output_path = PROCESSED_DIR / "pakistan_jobs_cleaned.csv"
    df.to_csv(output_path, index=False)

    print(f"Original rows: {original_rows:,}")
    print(f"Duplicates removed: {duplicates:,}")
    print(f"Remaining rows: {len(df):,}")
    print(f"Missing values: {df.isna().sum().sum():,}")
    print(f"Saved: {output_path}")


def clean_global_dataset():
    print("\n" + "=" * 65)
    print("CLEANING GLOBAL DATASET")
    print("=" * 65)

    file_path = RAW_DIR / "jobs_global_2026_sample.csv"
    df = pd.read_csv(file_path, encoding="utf-8-sig", low_memory=False)

    original_rows = len(df)

    # Clean text columns
    df = clean_text_columns(df)

    # Standardize employment types
    df["employment_type"] = (
        df["employment_type"]
        .str.lower()
        .str.strip()
        .replace({
            "full time": "full-time",
            "fulltime": "full-time",
            "full_time": "full-time",
            "full-time": "full-time",
            "part time": "part-time",
            "part_time": "part-time",
            "part-time": "part-time",
        })
    )

    # Standardize workplace types
    df["workplace_type"] = (
        df["workplace_type"]
        .str.lower()
        .str.strip()
    )

    # Standardize country codes
    df["country_code"] = df["country_code"].str.upper()

    # Convert posting dates
    df["posted_at"] = pd.to_datetime(
        df["posted_at"],
        errors="coerce",
        format="mixed",
        utc=True
    )

    # Validate salary values
    for column in ["salary_min", "salary_max"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    invalid_salary = (
        (df["salary_min"] < 0) |
        (df["salary_max"] < 0) |
        (
            df["salary_min"].notna() &
            df["salary_max"].notna() &
            (df["salary_min"] > df["salary_max"])
        )
    )

    invalid_salary_count = invalid_salary.sum()

    # Mark invalid salary values as missing
    df.loc[invalid_salary, ["salary_min", "salary_max"]] = float("nan")

    # Normalize salary currency and period
    df["salary_currency"] = df["salary_currency"].str.upper()
    df["salary_period"] = df["salary_period"].str.lower().str.strip()

    # Remove exact duplicate rows
    duplicates = df.duplicated().sum()
    df = df.drop_duplicates().copy()

    # Save cleaned dataset
    output_path = PROCESSED_DIR / "global_jobs_cleaned.csv"
    df.to_csv(output_path, index=False)

    print(f"Original rows: {original_rows:,}")
    print(f"Duplicates removed: {duplicates:,}")
    print(f"Invalid salary records: {invalid_salary_count:,}")
    print(f"Remaining rows: {len(df):,}")
    print(f"Missing values: {df.isna().sum().sum():,}")
    print(f"Saved: {output_path}")


def main():
    clean_pakistan_dataset()
    clean_global_dataset()

    print("\n" + "=" * 65)
    print("DATA CLEANING COMPLETED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()
