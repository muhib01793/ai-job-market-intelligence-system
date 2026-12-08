
import pandas as pd

from fastapi import APIRouter, HTTPException

from app.config import GLOBAL_DATA

router = APIRouter(
    prefix="/api/salary",
    tags=["Salary Intelligence"]
)


@router.get("/")
def get_salary_intelligence():

    if not GLOBAL_DATA.exists():
        raise HTTPException(
            status_code=404,
            detail="Global dataset not found"
        )

    try:
        df = pd.read_csv(GLOBAL_DATA)

        required_columns = [
            "salary_min",
            "salary_max",
            "salary_currency",
            "salary_period"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            raise HTTPException(
                status_code=500,
                detail=f"Missing salary columns: {missing_columns}"
            )

        # Convert salary columns to numeric
        df["salary_min"] = pd.to_numeric(
            df["salary_min"], errors="coerce"
        )

        df["salary_max"] = pd.to_numeric(
            df["salary_max"], errors="coerce"
        )

        # Clean currency and period
        df["salary_currency"] = (
            df["salary_currency"]
            .astype("string")
            .str.strip()
            .str.upper()
        )

        df["salary_period"] = (
            df["salary_period"]
            .astype("string")
            .str.strip()
            .str.lower()
        )

        # Keep complete and valid salary records
        salary_df = df.dropna(
            subset=[
                "salary_min",
                "salary_max",
                "salary_currency",
                "salary_period"
            ]
        ).copy()

        salary_df = salary_df[
            (salary_df["salary_min"] > 0)
            & (salary_df["salary_max"] >= salary_df["salary_min"])
            & (salary_df["salary_currency"] != "")
            & (salary_df["salary_period"] != "")
        ].copy()

        if salary_df.empty:
            return {
                "status": "success",
                "message": "No valid salary records found",
                "total_salary_records": 0,
                "salary_groups": [],
                "top_paying_jobs": []
            }

        # Midpoint of salary range
        salary_df["salary_midpoint"] = (
            salary_df["salary_min"]
            + salary_df["salary_max"]
        ) / 2

        # Currency and period wise analysis
        grouped = (
            salary_df
            .groupby(
                ["salary_currency", "salary_period"],
                dropna=True
            )
            .agg(
                records=("salary_midpoint", "count"),
                average_salary=("salary_midpoint", "mean"),
                minimum_salary=("salary_min", "min"),
                maximum_salary=("salary_max", "max")
            )
            .reset_index()
        )

        salary_groups = []

        for _, row in grouped.iterrows():
            salary_groups.append({
                "currency": str(row["salary_currency"]),
                "period": str(row["salary_period"]),
                "records": int(row["records"]),
                "average_salary": round(
                    float(row["average_salary"]), 2
                ),
                "minimum_salary": round(
                    float(row["minimum_salary"]), 2
                ),
                "maximum_salary": round(
                    float(row["maximum_salary"]), 2
                )
            })

        # Top-paying job titles, separated by currency and period
        title_col = next(
            (
                col for col in
                ["job_title_clean", "title", "Job Name"]
                if col in salary_df.columns
            ),
            None
        )

        top_paying_jobs = []

        if title_col:
            salary_df[title_col] = (
                salary_df[title_col]
                .astype("string")
                .str.strip()
            )

            job_groups = (
                salary_df
                .dropna(subset=[title_col])
                .groupby(
                    [
                        "salary_currency",
                        "salary_period",
                        title_col
                    ]
                )
                .agg(
                    records=("salary_midpoint", "count"),
                    average_salary=("salary_midpoint", "mean")
                )
                .reset_index()
            )

            # Require at least 3 records for a more meaningful comparison
            job_groups = job_groups[
                job_groups["records"] >= 3
            ]

            job_groups = job_groups.sort_values(
                "average_salary",
                ascending=False
            )

            for _, row in job_groups.head(20).iterrows():
                top_paying_jobs.append({
                    "job_title": str(row[title_col]),
                    "currency": str(row["salary_currency"]),
                    "period": str(row["salary_period"]),
                    "records": int(row["records"]),
                    "average_salary": round(
                        float(row["average_salary"]), 2
                    )
                })

        return {
            "status": "success",
            "market": "Global",
            "total_salary_records": int(len(salary_df)),
            "currency_period_groups": int(len(salary_groups)),
            "salary_groups": salary_groups,
            "top_paying_jobs": top_paying_jobs
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
