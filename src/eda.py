
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DIR = PROJECT_ROOT / "data" / "raw"
FIGURE_DIR = PROJECT_ROOT / "reports" / "figures"
RESULT_DIR = PROJECT_ROOT / "reports" / "results"

FIGURE_DIR.mkdir(parents=True, exist_ok=True)
RESULT_DIR.mkdir(parents=True, exist_ok=True)

PAKISTAN_FILE = RAW_DIR / "jobs_pakistan_2019_2021.csv"
GLOBAL_FILE = RAW_DIR / "jobs_global_2026_sample.csv"


# --------------------------------------------------
# 2. HELPER FUNCTIONS
# --------------------------------------------------

def save_bar_chart(df, column, dataset_name, title, filename):
    """Create an interactive Plotly bar chart."""

    if column not in df.columns:
        return

    values = (
        df[column]
        .fillna("Unknown")
        .astype(str)
        .replace("", "Unknown")
        .value_counts()
        .head(15)
        .reset_index()
    )

    values.columns = [column, "job_count"]

    fig = px.bar(
        values,
        x="job_count",
        y=column,
        orientation="h",
        title=title,
        text="job_count",
        labels={
            "job_count": "Number of Jobs",
            column: column.replace("_", " ").title(),
        },
        template="plotly_dark",
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"},
        height=600,
    )

    output = FIGURE_DIR / f"{dataset_name}_{filename}.html"
    fig.write_html(output)

    print(f"Saved chart: {output}")


def save_date_chart(df, date_column, dataset_name):
    """Analyze job posting counts by month."""

    dates = pd.to_datetime(df[date_column], errors="coerce", utc=True)

    monthly = (
        dates.dropna()
        .dt.strftime("%Y-%m")
        .value_counts()
        .sort_index()
        .reset_index()
    )

    if monthly.empty:
        print(f"No valid dates found for {dataset_name}.")
        return

    monthly.columns = ["month", "job_count"]

    fig = px.line(
        monthly,
        x="month",
        y="job_count",
        markers=True,
        title=f"{dataset_name.title()} Job Postings by Month",
        template="plotly_dark",
        labels={
            "month": "Month",
            "job_count": "Number of Jobs",
        },
    )

    output = FIGURE_DIR / f"{dataset_name}_monthly_postings.html"
    fig.write_html(output)

    print(f"Saved chart: {output}")


def save_missing_values_chart(df, dataset_name):
    """Create a static missing-values chart."""

    missing = df.isna().sum()
    missing = missing[missing > 0].sort_values(ascending=False)

    if missing.empty:
        print(f"No missing values in {dataset_name}.")
        return

    plt.figure(figsize=(12, 6))

    sns.barplot(
        x=missing.values,
        y=missing.index,
    )

    plt.title(f"{dataset_name.title()} - Missing Values by Column")
    plt.xlabel("Missing Values")
    plt.ylabel("Column")
    plt.tight_layout()

    output = FIGURE_DIR / f"{dataset_name}_missing_values.png"
    plt.savefig(output, dpi=150)
    plt.close()

    print(f"Saved chart: {output}")


# --------------------------------------------------
# 3. PAKISTAN DATASET EDA
# --------------------------------------------------

def analyze_pakistan():
    print("\n" + "=" * 65)
    print("PAKISTAN DATASET - EDA")
    print("=" * 65)

    df = pd.read_csv(PAKISTAN_FILE, encoding="utf-8-sig")

    print(f"Dataset shape: {df.shape}")

    print("\nTop job titles:")
    print(df["Job Name"].value_counts().head(10))

    print("\nTop cities:")
    print(df["City"].value_counts().head(10))

    print("\nJob types:")
    print(df["Job Type"].value_counts())

    print("\nTop departments:")
    print(df["Department"].value_counts().head(10))

    # Save category charts
    save_bar_chart(
        df, "Job Name", "pakistan",
        "Pakistan - Top 15 Job Titles",
        "top_job_titles",
    )

    save_bar_chart(
        df, "City", "pakistan",
        "Pakistan - Top 15 Cities",
        "top_cities",
    )

    save_bar_chart(
        df, "Department", "pakistan",
        "Pakistan - Top 15 Departments",
        "top_departments",
    )

    save_bar_chart(
        df, "Job Type", "pakistan",
        "Pakistan - Job Types",
        "job_types",
    )

    save_date_chart(df, "Date Posted", "pakistan")
    save_missing_values_chart(df, "pakistan")

    # Save top cities as a CSV report
    city_report = (
        df["City"]
        .fillna("Unknown")
        .value_counts()
        .head(20)
        .rename_axis("city")
        .reset_index(name="job_count")
    )

    city_report.to_csv(
        RESULT_DIR / "pakistan_top_cities.csv",
        index=False,
    )

    print("\nPakistan EDA completed.")


# --------------------------------------------------
# 4. GLOBAL DATASET EDA
# --------------------------------------------------

def analyze_global():
    print("\n" + "=" * 65)
    print("GLOBAL DATASET - EDA")
    print("=" * 65)

    df = pd.read_csv(
        GLOBAL_FILE,
        encoding="utf-8-sig",
        low_memory=False,
    )

    print(f"Dataset shape: {df.shape}")

    print("\nTop job titles:")
    print(df["title"].value_counts().head(10))

    print("\nTop countries:")
    print(df["country_code"].value_counts().head(15))

    print("\nEmployment types:")
    print(df["employment_type"].value_counts().head(10))

    print("\nWorkplace types:")
    print(df["workplace_type"].value_counts())

    print("\nTop departments:")
    print(df["department"].value_counts().head(10))

    # Save category charts
    save_bar_chart(
        df, "title", "global",
        "Global - Top 15 Job Titles",
        "top_job_titles",
    )

    save_bar_chart(
        df, "country_code", "global",
        "Global - Top 15 Countries",
        "top_countries",
    )

    save_bar_chart(
        df, "employment_type", "global",
        "Global - Employment Types",
        "employment_types",
    )

    save_bar_chart(
        df, "workplace_type", "global",
        "Global - Workplace Types",
        "workplace_types",
    )

    save_bar_chart(
        df, "department", "global",
        "Global - Top 15 Departments",
        "top_departments",
    )

    save_date_chart(df, "posted_at", "global")
    save_missing_values_chart(df, "global")

    # Save top countries report
    country_report = (
        df["country_code"]
        .fillna("Unknown")
        .value_counts()
        .head(30)
        .rename_axis("country_code")
        .reset_index(name="job_count")
    )

    country_report.to_csv(
        RESULT_DIR / "global_top_countries.csv",
        index=False,
    )

    # ----------------------------------------------
    # Salary analysis
    # ----------------------------------------------

    print("\nSalary analysis:")

    salary_df = df.copy()

    salary_df["salary_min"] = pd.to_numeric(
        salary_df["salary_min"],
        errors="coerce",
    )

    salary_df["salary_max"] = pd.to_numeric(
        salary_df["salary_max"],
        errors="coerce",
    )

    valid_salary = salary_df[
        salary_df["salary_min"].notna()
        & salary_df["salary_max"].notna()
        & (salary_df["salary_min"] >= 0)
        & (salary_df["salary_max"] >= salary_df["salary_min"])
        & salary_df["salary_currency"].notna()
        & salary_df["salary_period"].notna()
    ].copy()

    valid_salary["salary_midpoint"] = (
        valid_salary["salary_min"] + valid_salary["salary_max"]
    ) / 2

    print(
        f"Records with valid salary range, currency and period: "
        f"{len(valid_salary)}"
    )

    if not valid_salary.empty:

        salary_groups = (
            valid_salary
            .groupby(["salary_currency", "salary_period"])
            .size()
            .reset_index(name="record_count")
            .sort_values("record_count", ascending=False)
        )

        salary_groups.to_csv(
            RESULT_DIR / "global_salary_currency_period_counts.csv",
            index=False,
        )

        print("\nSalary records by currency and period:")
        print(salary_groups.head(10).to_string(index=False))

        # Plot only the most common currency + period.
        # Never mix different currencies or salary periods.
        best_group = salary_groups.iloc[0]

        selected = valid_salary[
            (valid_salary["salary_currency"] == best_group["salary_currency"])
            & (valid_salary["salary_period"] == best_group["salary_period"])
        ]

        print(
            "\nSalary chart selection:",
            best_group["salary_currency"],
            "/",
            best_group["salary_period"],
        )

        fig = px.histogram(
            selected,
            x="salary_midpoint",
            nbins=30,
            title=(
                "Global Salary Distribution - "
                f"{best_group['salary_currency']} / "
                f"{best_group['salary_period']}"
            ),
            template="plotly_dark",
            labels={
                "salary_midpoint": "Salary Midpoint",
                "count": "Number of Jobs",
            },
        )

        output = FIGURE_DIR / "global_salary_distribution.html"
        fig.write_html(output)

        print(f"Saved chart: {output}")

    else:
        print("Not enough valid salary records for salary analysis.")

    print("\nGlobal EDA completed.")


# --------------------------------------------------
# 5. MAIN
# --------------------------------------------------

def main():

    if not PAKISTAN_FILE.exists():
        print(f"Pakistan dataset not found: {PAKISTAN_FILE}")
        return

    if not GLOBAL_FILE.exists():
        print(f"Global dataset not found: {GLOBAL_FILE}")
        return

    analyze_pakistan()
    analyze_global()

    print("\n" + "=" * 65)
    print("EDA COMPLETED SUCCESSFULLY")
    print(f"Interactive charts: {FIGURE_DIR}")
    print(f"CSV reports: {RESULT_DIR}")
    print("=" * 65)


if __name__ == "__main__":
    main()
