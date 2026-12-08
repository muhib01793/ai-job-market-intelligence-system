
from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    GridSearchCV
)
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.svm import LinearSVC

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
MODEL_DIR = PROJECT_ROOT / "models" / "tuned"
REPORT_DIR = PROJECT_ROOT / "reports" / "results"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def get_tuning_configs():

    return {
        "Logistic Regression": {
            "estimator": LogisticRegression(
                max_iter=2000,
                class_weight="balanced",
                random_state=42
            ),
            "params": {
                "classifier__C": [0.5, 1.0, 2.0]
            }
        },

        "Linear SVM": {
            "estimator": LinearSVC(
                class_weight="balanced",
                random_state=42
            ),
            "params": {
                "classifier__C": [0.5, 1.0, 2.0]
            }
        },

        "SGD Classifier": {
            "estimator": SGDClassifier(
                loss="log_loss",
                class_weight="balanced",
                max_iter=1000,
                random_state=42
            ),
            "params": {
                "classifier__alpha": [0.0001, 0.001],
                "classifier__penalty": ["l2", "l1"]
            }
        }
    }


def tune_dataset(dataset_name, file_name, target_column, text_builder):

    print("\n" + "=" * 70)
    print(f"{dataset_name.upper()} - HYPERPARAMETER TUNING")
    print("=" * 70)

    df = pd.read_csv(
        PROCESSED_DIR / file_name,
        low_memory=False
    )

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

    cv = StratifiedKFold(
        n_splits=3,
        shuffle=True,
        random_state=42
    )

    results = []

    for model_name, config in get_tuning_configs().items():

        print("\n" + "-" * 65)
        print(f"Tuning: {model_name}")
        print("-" * 65)

        pipeline = Pipeline([
            (
                "tfidf",
                TfidfVectorizer(
                    max_features=3000,
                    ngram_range=(1, 2),
                    min_df=2,
                    max_df=0.95,
                    stop_words="english",
                    strip_accents="unicode"
                )
            ),
            ("classifier", config["estimator"])
        ])

        grid = GridSearchCV(
            estimator=pipeline,
            param_grid=config["params"],
            scoring="f1_macro",
            cv=cv,
            n_jobs=1,
            refit=True,
            verbose=1
        )

        grid.fit(X_train, y_train)

        best_model = grid.best_estimator_
        predictions = best_model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)
        precision = precision_score(
            y_test, predictions,
            average="macro",
            zero_division=0
        )
        recall = recall_score(
            y_test, predictions,
            average="macro",
            zero_division=0
        )
        f1 = f1_score(
            y_test, predictions,
            average="macro",
            zero_division=0
        )

        print("\nBest parameters:")
        print(grid.best_params_)

        print(f"Best CV Macro F1: {grid.best_score_:.4f}")
        print(f"Test Accuracy: {accuracy:.4f}")
        print(f"Test Precision: {precision:.4f}")
        print(f"Test Recall: {recall:.4f}")
        print(f"Test Macro F1: {f1:.4f}")

        safe_name = model_name.lower().replace(" ", "_")

        model_path = (
            MODEL_DIR /
            f"{dataset_name.lower()}_{safe_name}_tuned.joblib"
        )

        joblib.dump(best_model, model_path)

        results.append({
            "dataset": dataset_name,
            "model": model_name,
            "best_cv_macro_f1": round(grid.best_score_, 4),
            "test_accuracy": round(accuracy, 4),
            "test_precision_macro": round(precision, 4),
            "test_recall_macro": round(recall, 4),
            "test_f1_macro": round(f1, 4),
            "best_parameters": str(grid.best_params_),
            "model_path": str(model_path)
        })

    results_df = pd.DataFrame(results).sort_values(
        by="best_cv_macro_f1",
        ascending=False
    )

    output_path = (
        REPORT_DIR /
        f"{dataset_name.lower()}_tuning_results.csv"
    )

    results_df.to_csv(output_path, index=False)

    print("\n" + "=" * 65)
    print(f"{dataset_name.upper()} TUNING COMPARISON")
    print("=" * 65)

    print(
        results_df[
            [
                "model",
                "best_cv_macro_f1",
                "test_accuracy",
                "test_f1_macro"
            ]
        ].to_string(index=False)
    )

    print(f"\nResults saved: {output_path}")

    return results_df


def main():

    all_results = []

    pakistan_results = tune_dataset(
        dataset_name="Pakistan",
        file_name="pakistan_jobs_engineered.csv",
        target_column="label",
        text_builder=lambda df: (
            df["job_title_clean"].fillna("") + " " +
            df["JD"].fillna("").astype(str)
        )
    )

    all_results.append(pakistan_results)

    global_results = tune_dataset(
        dataset_name="Global",
        file_name="global_jobs_engineered.csv",
        target_column="workplace_category",
        text_builder=lambda df: df["job_title_clean"]
    )

    all_results.append(global_results)

    combined = pd.concat(all_results, ignore_index=True)

    combined_path = REPORT_DIR / "all_tuning_results.csv"
    combined.to_csv(combined_path, index=False)

    print("\n" + "=" * 70)
    print("HYPERPARAMETER TUNING COMPLETED")
    print("=" * 70)
    print(f"Models tuned: {len(combined)}")
    print(f"Combined report: {combined_path}")


if __name__ == "__main__":
    main()
