
import pandas as pd

from fastapi import APIRouter, HTTPException

from app.config import PAKISTAN_DATA, GLOBAL_DATA

router = APIRouter(
    prefix="/api/overview",
    tags=["Overview"]
)


def get_column(df, possible_names):
    """Find a column using possible column names."""
    for name in possible_names:
        if name in df.columns:
            return name
    return None


def analyze_dataset(file_path, market_name):
    """Calculate overview KPIs from a dataset."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"{market_name} dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    company_col = get_column(
        df,
        ["Company Name", "company_name", "company_name_clean"]
    )

    city_col = get_column(
        df,
        ["city_clean", "City", "city"]
    )

    date_col = get_column(
        df,
        ["Date Posted", "posted_at"]
    )

    total_jobs = len(df)

    unique_companies = (
        int(df[company_col].nunique())
        if company_col else None
    )

    unique_cities = (
        int(df[city_col].nunique())
        if city_col else None
    )

    latest_posting_date = None

    if date_col:
        dates = pd.to_datetime(
            df[date_col],
            errors="coerce"
        ).dropna()

        if not dates.empty:
            latest_posting_date = dates.max().strftime("%Y-%m-%d")

    return {
        "market": market_name,
        "total_jobs": total_jobs,
        "unique_companies": unique_companies,
        "unique_cities": unique_cities,
        "latest_posting_date": latest_posting_date
    }


@router.get("/")
def get_overview():

    try:
        pakistan = analyze_dataset(
            PAKISTAN_DATA,
            "Pakistan"
        )

        global_market = analyze_dataset(
            GLOBAL_DATA,
            "Global"
        )

        return {
            "status": "success",
            "total_jobs": (
                pakistan["total_jobs"]
                + global_market["total_jobs"]
            ),
            "markets": {
                "pakistan": pakistan,
                "global": global_market
            }
        }

    except FileNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
