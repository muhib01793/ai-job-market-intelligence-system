
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def engineer_pakistan_features():
    print("\n" + "=" * 65)
    print("PAKISTAN FEATURE ENGINEERING")
    print("=" * 65)

    path = PROCESSED_DIR / "pakistan_jobs_preprocessed.csv"
    df = pd.read_csv(path, low_memory=False)

    # Normalize department names for grouping
    department = (
        df["department_clean"]
        .fillna("unknown")
        .str.replace(r"\bjobs?\b", "", regex=True)
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )

    df["department_group"] = department.replace("", "unknown")

    # Job description information
    df["has_job_description"] = (
        df["JD"].notna() & df["JD"].astype(str).str.strip().ne("")
    ).astype(int)

    # Job description length category
    df["description_category"] = pd.cut(
        df["jd_word_count"],
        bins=[-1, 0, 50, 150, float("inf")],
        labels=["empty", "short", "medium", "long"]
    ).astype("string")

    # Posting quarter
    df["posting_quarter"] = (
        pd.to_numeric(df["posting_month"], errors="coerce")
        .apply(
            lambda month: (
                f"Q{int((month - 1) // 3) + 1}"
                if pd.notna(month) else "unknown"
            )
        )
    )

    output = PROCESSED_DIR / "pakistan_jobs_engineered.csv"
    df.to_csv(output, index=False)

    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print("\nDepartment groups:")
    print(df["department_group"].value_counts().head(10))
    print("\nDescription categories:")
    print(df["description_category"].value_counts(dropna=False))
    print(f"\nSaved: {output}")


def engineer_global_features():
    print("\n" + "=" * 65)
    print("GLOBAL FEATURE ENGINEERING")
    print("=" * 65)

    path = PROCESSED_DIR / "global_jobs_preprocessed.csv"
    df = pd.read_csv(path, low_memory=False)

    # Salary midpoint: only when both bounds exist
    df["salary_midpoint"] = (
        df["salary_min"] + df["salary_max"]
    ) / 2

    # Salary availability
    df["has_salary_information"] = (
        df["salary_min"].notna() & df["salary_max"].notna()
    ).astype(int)

    # Workplace category
    df["workplace_category"] = (
        df["workplace_type_clean"]
        .fillna("unknown")
        .replace("unspecified", "unknown")
    )

    # Employment category
    employment = df["employment_type_clean"].fillna("unknown")

    df["employment_category"] = employment.replace({
        "full time": "full-time",
        "fulltime": "full-time",
        "full_time": "full-time",
        "part time": "part-time",
        "part_time": "part-time",
    })

    # Posting quarter
    df["posting_quarter"] = (
        pd.to_numeric(df["posting_month"], errors="coerce")
        .apply(
            lambda month: (
                f"Q{int((month - 1) // 3) + 1}"
                if pd.notna(month) else "unknown"
            )
        )
    )

    # Job description not available in this dataset.
    # Do not fabricate description-based features.

    output = PROCESSED_DIR / "global_jobs_engineered.csv"
    df.to_csv(output, index=False)

    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")

    print("\nWorkplace categories:")
    print(df["workplace_category"].value_counts(dropna=False))

    print("\nEmployment categories:")
    print(df["employment_category"].value_counts().head(10))

    print("\nSalary information:")
    print(df["has_salary_information"].value_counts())

    print(f"\nSaved: {output}")


def main():
    engineer_pakistan_features()
    engineer_global_features()

    print("\n" + "=" * 65)
    print("FEATURE ENGINEERING COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
