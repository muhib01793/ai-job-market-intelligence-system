
from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
MODEL_DIR = PROJECT_ROOT / "models" / "trained"
REPORT_DIR = PROJECT_ROOT / "reports" / "results"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


def evaluate_dataset(dataset_name, file_name, target_column, text_builder, models):

    print("\n" + "=" * 70)
    print(f"{dataset_name.upper()} - DETAILED MODEL EVALUATION")
    print("=" * 70)

    df = pd.read_csv(PROCESSED_DIR / file_name, low_memory=False)

    df = df[df[target_column].notna()].copy()

    if target_column == "workplace_category":
        df = df[
            ~df[target_column].isin(["unknown", "unspecified"])
        ].copy()

    X = text_builder(df).fillna("").astype(str)
    y = df[target_column].astype(str)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    results = []

    for model_name in models:

        model_path = MODEL_DIR / (
            f"{dataset_name.lower()}_{model_name.lower().replace(' ', '_')}.joblib"
        )

        if not model_path.exists():
            print(f"\nModel not found: {model_path.name}")
            continue

        print("\n" + "-" * 65)
        print(f"Evaluating: {model_name}")
        print("-" * 65)

        model = joblib.load(model_path)

        predictions = model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)
        precision = precision_score(
            y_test, predictions, average="macro", zero_division=0
        )
        recall = recall_score(
            y_test, predictions, average="macro", zero_division=0
        )
        f1 = f1_score(
            y_test, predictions, average="macro", zero_division=0
        )

        print(f"Accuracy:  {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"Macro F1:  {f1:.4f}")

        # Detailed classification report
        report = classification_report(
            y_test,
            predictions,
            output_dict=True,
            zero_division=0
        )

        report_df = pd.DataFrame(report).transpose()

        report_path = REPORT_DIR / (
            f"{dataset_name.lower()}_{model_name.lower().replace(' ', '_')}_evaluation.csv"
        )

        report_df.to_csv(report_path)

        # Confusion matrix
        labels = sorted(y.unique())

        matrix = confusion_matrix(
            y_test,
            predictions,
            labels=labels
        )

        matrix_df = pd.DataFrame(
            matrix,
            index=labels,
            columns=labels
        )

        matrix_path = REPORT_DIR / (
            f"{dataset_name.lower()}_{model_name.lower().replace(' ', '_')}_confusion_matrix.csv"
        )

        matrix_df.to_csv(matrix_path)

        results.append({
            "dataset": dataset_name,
            "model": model_name,
            "accuracy": round(accuracy, 4),
            "precision_macro": round(precision, 4),
            "recall_macro": round(recall, 4),
            "f1_macro": round(f1, 4)
        })

        print(f"Classification report saved: {report_path.name}")
        print(f"Confusion matrix saved: {matrix_path.name}")

    results_df = pd.DataFrame(results)

    if not results_df.empty:

        results_df = results_df.sort_values(
            by="f1_macro",
            ascending=False
        )

        comparison_path = REPORT_DIR / (
            f"{dataset_name.lower()}_evaluation_comparison.csv"
        )

        results_df.to_csv(comparison_path, index=False)

        print("\nMODEL EVALUATION COMPARISON")
        print(results_df.to_string(index=False))

        print(f"\nComparison saved: {comparison_path}")

    return results_df


def main():

    tuned_models = [
        "Logistic Regression",
        "Linear SVM",
        "SGD Classifier"
    ]

    all_results = []

    pakistan = evaluate_dataset(
        dataset_name="Pakistan",
        file_name="pakistan_jobs_engineered.csv",
        target_column="label",
        text_builder=lambda df: (
            df["job_title_clean"].fillna("") + " " +
            df["JD"].fillna("").astype(str)
        ),
        models=tuned_models
    )

    global_results = evaluate_dataset(
        dataset_name="Global",
        file_name="global_jobs_engineered.csv",
        target_column="workplace_category",
        text_builder=lambda df: df["job_title_clean"],
        models=tuned_models
    )

    all_results.extend([pakistan, global_results])

    combined = pd.concat(all_results, ignore_index=True)

    combined_path = REPORT_DIR / "final_evaluation_comparison.csv"

    combined.to_csv(combined_path, index=False)

    print("\n" + "=" * 70)
    print("MODEL EVALUATION COMPLETED")
    print("=" * 70)

    print(f"Total evaluated models: {len(combined)}")
    print(f"Final report: {combined_path}")


if __name__ == "__main__":
    main()
