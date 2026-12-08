
from pathlib import Path
import pandas as pd


# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Dataset paths
DATASETS = {
    "Pakistan": RAW_DATA_DIR / "jobs_pakistan_2019_2021.csv",
    "Global": RAW_DATA_DIR / "jobs_global_2026_sample.csv",
}


def load_dataset(name: str, file_path: Path) -> pd.DataFrame:
    """Load one CSV dataset and display its basic information."""

    print("\n" + "=" * 70)
    print(f"{name.upper()} DATASET")
    print("=" * 70)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    df = pd.read_csv(
        file_path,
        encoding="utf-8-sig",
        low_memory=False
    )

    print(f"\nFile: {file_path.name}")
    print(f"Rows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]:,}")

    print("\nColumn names:")
    for column in df.columns:
        print(f"- {column}")

    print("\nData types:")
    print(df.dtypes)

    print("\nFirst 5 records:")
    print(df.head().to_string())

    print("\nDataset loaded successfully.")

    return df


def main():
    datasets = {}

    for name, file_path in DATASETS.items():
        datasets[name] = load_dataset(name, file_path)

    print("\n" + "=" * 70)
    print("DATASET LOADING SUMMARY")
    print("=" * 70)

    for name, df in datasets.items():
        print(f"{name}: {df.shape[0]:,} rows, {df.shape[1]} columns")

    print("\nAll datasets loaded successfully.")


if __name__ == "__main__":
    main()
