
import json
import joblib
import pandas as pd

from app.config import (
    PAKISTAN_MODEL,
    GLOBAL_MODEL,
    PAKISTAN_DATA,
    GLOBAL_DATA
)


def inspect_model(model_path, market_name):

    print("\n" + "=" * 65)
    print(f"{market_name.upper()} MODEL INSPECTION")
    print("=" * 65)

    if not model_path.exists():
        print(f"ERROR: Model not found: {model_path}")
        return

    try:
        model = joblib.load(model_path)

        print("\nModel file:", model_path.name)
        print("Model class:", type(model).__name__)

        # Inspect pipeline steps
        if hasattr(model, "named_steps"):

            print("\nPIPELINE STEPS:")

            for step_name, step in model.named_steps.items():

                print(
                    f"\nStep: {step_name}"
                )

                print(
                    "Class:",
                    type(step).__name__
                )

                # Display important configuration
                if hasattr(step, "get_params"):

                    params = step.get_params(deep=False)

                    important_params = [
                        "max_features",
                        "ngram_range",
                        "lowercase",
                        "stop_words",
                        "analyzer",
                        "C",
                        "alpha",
                        "penalty"
                    ]

                    for key in important_params:

                        if key in params:
                            print(
                                f"{key}: {params[key]}"
                            )

                # Check fitted vocabulary
                if hasattr(step, "vocabulary_"):
                    print(
                        "Vocabulary size:",
                        len(step.vocabulary_)
                    )

        else:
            print("\nNo named pipeline steps found.")

        # Inspect input features
        if hasattr(model, "feature_names_in_"):
            print(
                "\nInput feature names:",
                list(model.feature_names_in_)
            )

        if hasattr(model, "n_features_in_"):
            print(
                "Number of input features:",
                model.n_features_in_
            )

        # Inspect prediction classes
        if hasattr(model, "classes_"):
            print(
                "\nPrediction classes:",
                model.classes_.tolist()
            )

        elif hasattr(model, "steps"):
            final_estimator = model.steps[-1][1]

            if hasattr(final_estimator, "classes_"):
                print(
                    "\nPrediction classes:",
                    final_estimator.classes_.tolist()
                )

        # Inspect model metadata
        metadata_path = model_path.with_suffix(".json")

        if metadata_path.exists():

            print("\nMODEL METADATA:")

            with open(
                metadata_path,
                "r",
                encoding="utf-8"
            ) as file:

                metadata = json.load(file)

            print(
                json.dumps(
                    metadata,
                    indent=4,
                    default=str
                )
            )

    except Exception as error:
        print("MODEL INSPECTION ERROR:", str(error))


def inspect_dataset(file_path, market_name):

    print("\n" + "=" * 65)
    print(f"{market_name.upper()} DATASET COLUMNS")
    print("=" * 65)

    if not file_path.exists():
        print(f"ERROR: Dataset not found: {file_path}")
        return

    try:
        df = pd.read_csv(
            file_path,
            nrows=5
        )

        print("\nColumns:")

        for column in df.columns:
            print(
                f"- {column}: {df[column].dtype}"
            )

        print("\nSample records:")
        print(
            df.head(3).to_string(index=False)
        )

    except Exception as error:
        print("DATASET INSPECTION ERROR:", str(error))


if __name__ == "__main__":

    inspect_model(
        PAKISTAN_MODEL,
        "Pakistan"
    )

    inspect_model(
        GLOBAL_MODEL,
        "Global"
    )

    inspect_dataset(
        PAKISTAN_DATA,
        "Pakistan"
    )

    inspect_dataset(
        GLOBAL_DATA,
        "Global"
    )

    print("\n" + "=" * 65)
    print("MODEL INSPECTION COMPLETED")
    print("=" * 65)
