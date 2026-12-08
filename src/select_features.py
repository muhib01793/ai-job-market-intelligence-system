
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def inspect_pakistan_targets():
    print("\n" + "=" * 65)
    print("PAKISTAN TARGET INSPECTION")
    print("=" * 65)

    df = pd.read_csv(
        PROCESSED_DIR / "pakistan_jobs_preprocessed.csv",
        low_memory=False
    )

    for column in ["label", "Job Type", "Department"]:
        print(f"\nColumn: {column}")
        print("Missing:", df[column].isna().sum())
        print("Unique values:", df[column].nunique())

        print("\nTop values:")
        print(df[column].value_counts(dropna=False).head(15))


def inspect_global_targets():
    print("\n" + "=" * 65)
    print("GLOBAL TARGET INSPECTION")
    print("=" * 65)

    df = pd.read_csv(
        PROCESSED_DIR / "global_jobs_preprocessed.csv",
        low_memory=False
    )

    for column in [
        "employment_type",
        "workplace_type",
        "department",
        "country_code",
        "salary_min",
        "salary_max",
    ]:
        print(f"\nColumn: {column}")
        print("Missing:", df[column].isna().sum())
        print("Unique values:", df[column].nunique())

        if df[column].nunique() < 30:
            print("\nValue distribution:")
            print(df[column].value_counts(dropna=False).head(15))


def main():
    inspect_pakistan_targets()
    inspect_global_targets()

    print("\n" + "=" * 65)
    print("TARGET INSPECTION COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
