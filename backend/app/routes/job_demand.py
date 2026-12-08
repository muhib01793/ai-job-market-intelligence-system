
import pandas as pd

from fastapi import APIRouter, HTTPException, Query

from app.config import PAKISTAN_DATA, GLOBAL_DATA

router = APIRouter(
    prefix="/api/job-demand",
    tags=["Job Demand"]
)


def get_column(df, candidates):
    for column in candidates:
        if column in df.columns:
            return column
    return None


def get_top_values(df, column, limit=10):
    if not column:
        return []

    values = (
        df[column]
        .dropna()
        .astype(str)
        .str.strip()
    )

    values = values[values != ""]

    return [
        {
            "name": str(name),
            "count": int(count)
        }
        for name, count in values.value_counts().head(limit).items()
    ]


@router.get("/")
def get_job_demand(
    market: str = Query(
        default="pakistan",
        pattern="^(pakistan|global)$"
    ),
    limit: int = Query(default=10, ge=1, le=50)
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

        title_col = get_column(
            df,
            ["job_title_clean", "Job Name", "title"]
        )

        city_col = get_column(
            df,
            ["city_clean", "City", "city"]
        )

        department_col = get_column(
            df,
            ["department_group", "department_clean", "Department", "department"]
        )

        employment_col = get_column(
            df,
            ["employment_category", "job_type_clean", "Job Type", "employment_type"]
        )

        return {
            "status": "success",
            "market": market,
            "total_records": len(df),
            "top_job_titles": get_top_values(
                df, title_col, limit
            ),
            "top_cities": get_top_values(
                df, city_col, limit
            ),
            "top_departments": get_top_values(
                df, department_col, limit
            ),
            "employment_types": get_top_values(
                df, employment_col, limit
            )
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
