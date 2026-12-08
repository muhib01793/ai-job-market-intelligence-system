
from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier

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

MODEL_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def get_models():
    return {
        "Logistic Regression": LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=42
        ),

        "Linear SVM": LinearSVC(
            class_weight="balanced",
            random_state=42
        ),

        "Naive Bayes": MultinomialNB(),

        "SGD Classifier": SGDClassifier(
            loss="log_loss",
            class_weight="balanced",
            max_iter=1000,
            random_state=42
        ),

        "Random Forest": RandomForestClassifier(
            n_estimators=100,
            class_weight="balanced_subsample",
            random_state=42,
            n_jobs=-1
        )
    }


def train_dataset(dataset_name, file_name, target_column, text_builder):

    print("\n" + "=" * 70)
    print(f"{dataset_name.upper()} - MODEL TRAINING")
    print("=" * 70)

    df = pd.read_csv(
        PROCESSED_DIR / file_name,
        low_memory=False
    )

    # Remove missing targets
    df = df[df[target_column].notna()].copy()

    # Exclude unknown and unspecified workplace categories
    if target_column == "workplace_category":
        df = df[
            ~df[target_column].isin(["unknown", "unspecified"])
        ].copy()

    # Build text input
    X = text_builder(df).fillna("").astype(str)
    y = df[target_column].astype(str)

    print(f"Usable records: {len(df):,}")
    print(f"Classes: {y.nunique()}")
    print("\nClass distribution:")
    print(y.value_counts().to_string())

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print(f"\nTraining records: {len(X_train):,}")
    print(f"Testing records: {len(X_test):,}")

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    results = []

    for model_name, classifier in get_models().items():

        print("\n" + "-" * 65)
        print(f"Training: {model_name}")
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
            ("classifier", classifier)
        ])

        # Cross-validation on training data only
        cv_scores = cross_val_score(
            pipeline,
            X_train,
            y_train,
            cv=cv,
            scoring="f1_macro",
            n_jobs=1
        )

        # Fit on complete training set
        pipeline.fit(X_train, y_train)

        # Evaluate on untouched test set
        predictions = pipeline.predict(X_test)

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

        cv_mean = cv_scores.mean()
        cv_std = cv_scores.std()

        print(f"CV Macro F1: {cv_mean:.4f} (+/- {cv_std:.4f})")
        print(f"Test Accuracy: {accuracy:.4f}")
        print(f"Test Precision: {precision:.4f}")
        print(f"Test Recall: {recall:.4f}")
        print(f"Test Macro F1: {f1:.4f}")

        # Save trained model
        safe_name = model_name.lower().replace(" ", "_")

        model_path = (
            MODEL_DIR /
            f"{dataset_name.lower()}_{safe_name}.joblib"
        )

        joblib.dump(pipeline, model_path)

        # Save confusion matrix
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

        matrix_path = (
            REPORT_DIR /
            f"{dataset_name.lower()}_{safe_name}_confusion_matrix.csv"
        )

        matrix_df.to_csv(matrix_path)

        # Save classification report
        report = classification_report(
            y_test,
            predictions,
            output_dict=True,
            zero_division=0
        )

        report_df = pd.DataFrame(report).transpose()

        classification_path = (
            REPORT_DIR /
            f"{dataset_name.lower()}_{safe_name}_classification_report.csv"
        )

        report_df.to_csv(classification_path)

        results.append({
            "dataset": dataset_name,
            "model": model_name,
            "cv_macro_f1_mean": round(cv_mean, 4),
            "cv_macro_f1_std": round(cv_std, 4),
            "test_accuracy": round(accuracy, 4),
            "test_precision_macro": round(precision, 4),
            "test_recall_macro": round(recall, 4),
            "test_f1_macro": round(f1, 4),
            "model_path": str(model_path)
        })

    # Save comparison results
    results_df = pd.DataFrame(results)

    results_df = results_df.sort_values(
        by="cv_macro_f1_mean",
        ascending=False
    )

    output_path = (
        REPORT_DIR /
        f"{dataset_name.lower()}_model_comparison.csv"
    )

    results_df.to_csv(output_path, index=False)

    print("\n" + "=" * 65)
    print(f"{dataset_name.upper()} MODEL COMPARISON")
    print("=" * 65)

    print(
        results_df[
            [
                "model",
                "cv_macro_f1_mean",
                "test_accuracy",
                "test_f1_macro"
            ]
        ].to_string(index=False)
    )

    print(f"\nComparison saved: {output_path}")

    return results_df


def main():

    all_results = []

    # Pakistan: combine title and job description
    pakistan_results = train_dataset(
        dataset_name="Pakistan",
        file_name="pakistan_jobs_engineered.csv",
        target_column="label",
        text_builder=lambda df: (
            df["job_title_clean"].fillna("") + " " +
            df["JD"].fillna("").astype(str)
        )
    )

    all_results.append(pakistan_results)

    # Global: predict workplace type using job title
    global_results = train_dataset(
        dataset_name="Global",
        file_name="global_jobs_engineered.csv",
        target_column="workplace_category",
        text_builder=lambda df: df["job_title_clean"]
    )

    all_results.append(global_results)

    # Combined model comparison
    combined = pd.concat(all_results, ignore_index=True)

    combined_path = REPORT_DIR / "all_model_comparison.csv"
    combined.to_csv(combined_path, index=False)

    print("\n" + "=" * 70)
    print("ALL MODEL TRAINING COMPLETED")
    print("=" * 70)
    print(f"Total models trained: {len(combined)}")
    print(f"Combined report: {combined_path}")


if __name__ == "__main__":
    main()
