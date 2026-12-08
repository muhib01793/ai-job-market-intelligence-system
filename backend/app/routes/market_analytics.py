
import pandas as pd

from fastapi import APIRouter, HTTPException, Query

from app.config import PAKISTAN_DATA, GLOBAL_DATA

router = APIRouter(
    prefix="/api/market-analytics",
    tags=["Market Analytics"]
)


def find_column(df, candidates):
    for column in candidates:
        if column in df.columns:
            return column
    return None


def distribution(df, column, limit=15):
    if not column:
        return []

    values = (
        df[column]
        .dropna()
        .astype(str)
        .str.strip()
    )

    values = values[values != ""]

    counts = values.value_counts().head(limit)

    return [
        {
            "name": str(name),
            "count": int(count)
        }
        for name, count in counts.items()
    ]


def monthly_trends(df, date_column):

    if not date_column:
        return []

    dates = pd.to_datetime(
        df[date_column],
        errors="coerce"
    ).dropna()

    if dates.empty:
        return []

    monthly = (
        dates.dt.to_period("M")
        .value_counts()
        .sort_index()
    )

    return [
        {
            "month": str(month),
            "job_count": int(count)
        }
        for month, count in monthly.items()
    ]


def yearly_trends(df, date_column):

    if not date_column:
        return []

    dates = pd.to_datetime(
        df[date_column],
        errors="coerce"
    ).dropna()

    if dates.empty:
        return []

    yearly = dates.dt.year.value_counts().sort_index()

    return [
        {
            "year": int(year),
            "job_count": int(count)
        }
        for year, count in yearly.items()
    ]


@router.get("/")
def get_market_analytics(
    market: str = Query(
        default="pakistan",
        pattern="^(pakistan|global)$"
    ),
    limit: int = Query(default=15, ge=1, le=50)
):

    file_path = (
        PAKISTAN_DATA
        if market == "pakistan"
        else GLOBAL_DATA
    )

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail=f"{market} dataset not found"
        )

    try:

        df = pd.read_csv(file_path)

        date_column = find_column(
            df,
            ["posted_at", "Date Posted"]
        )

        country_column = find_column(
            df,
            ["country_code"]
        )

        employment_column = find_column(
            df,
            [
                "employment_category",
                "job_type_clean",
                "employment_type",
                "Job Type"
            ]
        )

        workplace_column = find_column(
            df,
            ["workplace_category", "workplace_type"]
        )

        department_column = find_column(
            df,
            [
                "department_group",
                "department_clean",
                "department",
                "Department"
            ]
        )

        city_column = find_column(
            df,
            ["city_clean", "city", "City"]
        )

        return {
            "status": "success",
            "market": market,
            "total_jobs": len(df),

            "monthly_trends": monthly_trends(
                df, date_column
            ),

            "yearly_trends": yearly_trends(
                df, date_column
            ),

            "country_distribution": distribution(
                df, country_column, limit
            ),

            "employment_distribution": distribution(
                df, employment_column, limit
            ),

            "workplace_distribution": distribution(
                df, workplace_column, limit
            ),

            "department_distribution": distribution(
                df, department_column, limit
            ),

            "city_distribution": distribution(
                df, city_column, limit
            )
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
