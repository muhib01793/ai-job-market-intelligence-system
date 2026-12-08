
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
REPORT_DIR = PROJECT_ROOT / "reports" / "results"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

DATASETS = {
    "pakistan": RAW_DIR / "jobs_pakistan_2019_2021.csv",
    "global": RAW_DIR / "jobs_global_2026_sample.csv",
}


def assess_data_quality(name, file_path):

    print("\n" + "=" * 65)
    print(f"{name.upper()} DATA QUALITY REPORT")
    print("=" * 65)

    df = pd.read_csv(file_path, encoding="utf-8-sig", low_memory=False)

    # Treat empty and whitespace-only strings as missing for assessment
    assessed = df.replace(r"^\s*$", pd.NA, regex=True)

    total_rows, total_columns = df.shape

    # Missing values
    missing_count = assessed.isna().sum()
    missing_percent = (missing_count / total_rows) * 100

    # Duplicate records
    duplicate_count = df.duplicated().sum()

    # Unique values
    unique_count = df.nunique(dropna=True)

    # Column-level report
    report = pd.DataFrame({
        "column": df.columns,
        "data_type": df.dtypes.astype(str).values,
        "missing_values": missing_count.values,
        "missing_percentage": missing_percent.round(2).values,
        "unique_values": unique_count.values,
    })

    report["duplicate_rows_in_dataset"] = duplicate_count

    # Overall summary
    total_cells = total_rows * total_columns
    missing_cells = int(missing_count.sum())
    completeness = (
        ((total_cells - missing_cells) / total_cells) * 100
        if total_cells else 0
    )

    print(f"\nTotal rows: {total_rows:,}")
    print(f"Total columns: {total_columns}")
    print(f"Duplicate rows: {duplicate_count:,}")
    print(f"Missing cells: {missing_cells:,}")
    print(f"Data completeness: {completeness:.2f}%")

    print("\nColumn-wise quality:")
    print(report.to_string(index=False))

    # Save column-level report
    report_path = REPORT_DIR / f"{name}_data_quality.csv"
    report.to_csv(report_path, index=False)

    # Save overall summary
    summary = pd.DataFrame([{
        "dataset": name,
        "total_rows": total_rows,
        "total_columns": total_columns,
        "duplicate_rows": duplicate_count,
        "missing_cells": missing_cells,
        "completeness_percentage": round(completeness, 2),
    }])

    summary_path = REPORT_DIR / f"{name}_quality_summary.csv"
    summary.to_csv(summary_path, index=False)

    print(f"\nReports saved:")
    print(report_path)
    print(summary_path)


def main():

    for name, file_path in DATASETS.items():

        if not file_path.exists():
            print(f"Dataset not found: {file_path}")
            continue

        assess_data_quality(name, file_path)

    print("\n" + "=" * 65)
    print("DATA QUALITY ASSESSMENT COMPLETED")
    print(f"Reports directory: {REPORT_DIR}")
    print("=" * 65)


if __name__ == "__main__":
    main()
