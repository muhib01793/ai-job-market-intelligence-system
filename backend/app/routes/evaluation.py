
import json
import pandas as pd

from typing import Literal
from fastapi import APIRouter, HTTPException, Query

from app.config import (
    REPORT_DIR,
    PAKISTAN_MODEL,
    GLOBAL_MODEL
)

router = APIRouter(
    prefix="/api/evaluation",
    tags=["Model Evaluation"]
)


def read_csv_report(file_path):

    if not file_path.exists():
        return None

    df = pd.read_csv(file_path)

    # Convert records safely for JSON response
    return json.loads(
        df.to_json(orient="records")
    )


def read_json_file(file_path):

    if not file_path.exists():
        return None

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def get_detail_reports(market, keyword):

    reports = []

    if not REPORT_DIR.exists():
        return reports

    for file_path in REPORT_DIR.rglob("*.csv"):

        filename = file_path.stem.lower()

        if (
            market in filename
            and keyword in filename
            and "comparison" not in filename
        ):

            reports.append({
                "file": str(
                    file_path.relative_to(REPORT_DIR)
                ),
                "records": read_csv_report(file_path)
            })

    return reports


def get_market_evaluation(market):

    comparison_path = (
        REPORT_DIR / f"{market}_evaluation_comparison.csv"
    )

    model_path = (
        PAKISTAN_MODEL
        if market == "pakistan"
        else GLOBAL_MODEL
    )

    metadata_path = model_path.with_suffix(".json")

    return {
        "market": market,
        "comparison": read_csv_report(comparison_path),
        "best_model_metadata": read_json_file(metadata_path),
        "classification_reports": get_detail_reports(
            market,
            "classification_report"
        ),
        "confusion_matrices": get_detail_reports(
            market,
            "confusion_matrix"
        )
    }


@router.get("/")
def get_model_evaluation(
    market: Literal[
        "all",
        "pakistan",
        "global"
    ] = Query(default="all")
):

    if not REPORT_DIR.exists():
        raise HTTPException(
            status_code=404,
            detail="Evaluation reports directory not found"
        )

    try:

        result = {
            "status": "success",
            "overall_comparison": None,
            "markets": {}
        }

        if market == "all":

            overall_path = (
                REPORT_DIR / "final_evaluation_comparison.csv"
            )

            result["overall_comparison"] = (
                read_csv_report(overall_path)
            )

            selected_markets = [
                "pakistan",
                "global"
            ]

        else:

            selected_markets = [market]

        for market_name in selected_markets:

            result["markets"][market_name] = (
                get_market_evaluation(market_name)
            )

        return result

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Evaluation report error: {str(error)}"
        )
