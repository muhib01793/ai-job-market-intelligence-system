
from pathlib import Path
import json
import shutil

import pandas as pd


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

REPORT_DIR = PROJECT_ROOT / "reports" / "results"
TRAINED_DIR = PROJECT_ROOT / "models" / "trained"
FINAL_DIR = PROJECT_ROOT / "models" / "final"

FINAL_DIR.mkdir(parents=True, exist_ok=True)


def select_best(dataset_name):

    print("\n" + "=" * 65)
    print(f"{dataset_name.upper()} - SELECTING BEST MODEL")
    print("=" * 65)

    # Load evaluation results
    report_path = (
        REPORT_DIR /
        f"{dataset_name.lower()}_evaluation_comparison.csv"
    )

    if not report_path.exists():
        raise FileNotFoundError(
            f"Evaluation report not found: {report_path}"
        )

    df = pd.read_csv(report_path)

    # Select model with highest Macro F1
    best = df.sort_values(
        by="f1_macro",
        ascending=False
    ).iloc[0]

    model_name = best["model"]

    # Original trained model
    source_path = TRAINED_DIR / (
        f"{dataset_name.lower()}_"
        f"{model_name.lower().replace(' ', '_')}.joblib"
    )

    if not source_path.exists():
        raise FileNotFoundError(
            f"Trained model not found: {source_path}"
        )

    # Final model destination
    destination_path = FINAL_DIR / (
        f"{dataset_name.lower()}_best_model.joblib"
    )

    shutil.copy2(source_path, destination_path)

    # Save model metadata
    metadata = {
        "dataset": dataset_name,
        "best_model": model_name,
        "accuracy": float(best["accuracy"]),
        "precision_macro": float(best["precision_macro"]),
        "recall_macro": float(best["recall_macro"]),
        "f1_macro": float(best["f1_macro"]),
        "selection_metric": "f1_macro",
        "model_file": destination_path.name
    }

    metadata_path = FINAL_DIR / (
        f"{dataset_name.lower()}_best_model.json"
    )

    with open(
        metadata_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            metadata,
            file,
            indent=4
        )

    # Display results
    print(f"\nBest Model: {model_name}")
    print(f"Accuracy: {metadata['accuracy']:.4f}")
    print(f"Precision: {metadata['precision_macro']:.4f}")
    print(f"Recall: {metadata['recall_macro']:.4f}")
    print(f"Macro F1: {metadata['f1_macro']:.4f}")

    print(f"\nModel saved: {destination_path}")
    print(f"Metadata saved: {metadata_path}")

    return metadata


def main():

    pakistan = select_best("Pakistan")
    global_model = select_best("Global")

    # Combined best-model summary
    summary = {
        "Pakistan": pakistan,
        "Global": global_model
    }

    summary_path = FINAL_DIR / "best_models_summary.json"

    with open(
        summary_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            summary,
            file,
            indent=4
        )

    print("\n" + "=" * 65)
    print("BEST MODEL SELECTION COMPLETED")
    print("=" * 65)

    print(f"Final models directory: {FINAL_DIR}")
    print(f"Summary saved: {summary_path}")


if __name__ == "__main__":
    main()
