
from functools import lru_cache
from typing import Literal

import joblib
import numpy as np

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.config import PAKISTAN_MODEL, GLOBAL_MODEL


router = APIRouter(
    prefix="/api/predictions",
    tags=["ML Predictions"]
)


class PredictionRequest(BaseModel):
    market: Literal["pakistan", "global"]

    job_title: str = Field(
        min_length=2,
        max_length=300
    )

    job_description: str = Field(
        default="",
        max_length=10000
    )


@lru_cache(maxsize=2)
def load_model(market: str):

    model_path = (
        PAKISTAN_MODEL
        if market == "pakistan"
        else GLOBAL_MODEL
    )

    if not model_path.exists():
        raise FileNotFoundError(
            f"Model not found: {model_path}"
        )

    return joblib.load(model_path)


@router.post("/")
def predict_job_category(request: PredictionRequest):

    # Clean input
    job_title = request.job_title.strip()
    job_description = request.job_description.strip()

    if not job_title:
        raise HTTPException(
            status_code=422,
            detail="Job title cannot be empty"
        )

    # Build text exactly according to training pipeline
    if request.market == "pakistan":

        if not job_description:
            raise HTTPException(
                status_code=422,
                detail="Job description is required for Pakistan prediction"
            )

        input_text = (
            job_title + " " + job_description
        )

        prediction_type = "job_category"

        model_name = "SGDClassifier"

    else:

        input_text = job_title

        prediction_type = "workplace_type"

        model_name = "LogisticRegression"

    try:

        # Load saved model
        model = load_model(request.market)

        # Generate prediction
        prediction = model.predict([input_text])[0]

        classifier = model.named_steps["classifier"]

        classes = classifier.classes_

        class_scores = []

        # Global model provides probability estimates
        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(
                [input_text]
            )[0]

            for class_name, score in zip(
                classes,
                probabilities
            ):

                class_scores.append({
                    "class": str(class_name),
                    "score": round(float(score), 4)
                })

            score_type = "probability"

        # Pakistan SGD model uses decision scores
        elif hasattr(model, "decision_function"):

            decision_scores = np.asarray(
                model.decision_function([input_text])
            ).reshape(-1)

            for class_name, score in zip(
                classes,
                decision_scores
            ):

                class_scores.append({
                    "class": str(class_name),
                    "score": round(float(score), 4)
                })

            score_type = "decision_score"

        else:

            score_type = "unavailable"

        return {
            "status": "success",
            "market": request.market,
            "prediction_type": prediction_type,
            "predicted_class": str(prediction),
            "model": model_name,
            "score_type": score_type,
            "class_scores": class_scores,
            "message": (
                "Decision scores are not calibrated probabilities."
                if score_type == "decision_score"
                else "Scores are model probability estimates."
            )
        }

    except FileNotFoundError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )
