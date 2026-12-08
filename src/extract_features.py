
from pathlib import Path

import joblib
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import save_npz


PROJECT_ROOT = Path(__file__).resolve().parents[1]

PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
FEATURE_DIR = PROCESSED_DIR / "features"
MODEL_DIR = PROJECT_ROOT / "models" / "vectorizers"

FEATURE_DIR.mkdir(parents=True, exist_ok=True)
MODEL_DIR.mkdir(parents=True, exist_ok=True)


def extract_pakistan_features():
    print("\n" + "=" * 65)
    print("PAKISTAN - TF-IDF FEATURE EXTRACTION")
    print("=" * 65)

    path = PROCESSED_DIR / "pakistan_jobs_preprocessed.csv"
    df = pd.read_csv(path, low_memory=False)

    # Combine job title and job description
    text_data = (
        df["job_title_clean"].fillna("") + " " +
        df["JD"].fillna("").astype(str)
    )

    vectorizer = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),
        min_df=2,
        max_df=0.95,
        stop_words="english",
        strip_accents="unicode"
    )

    matrix = vectorizer.fit_transform(text_data)

    # Save sparse feature matrix
    matrix_path = FEATURE_DIR / "pakistan_tfidf.npz"
    save_npz(matrix_path, matrix)

    # Save fitted vectorizer
    vectorizer_path = MODEL_DIR / "pakistan_tfidf_vectorizer.joblib"
    joblib.dump(vectorizer, vectorizer_path)

    print(f"Total records: {matrix.shape[0]:,}")
    print(f"Extracted features: {matrix.shape[1]:,}")
    print(f"Non-zero values: {matrix.nnz:,}")
    print(f"Matrix shape: {matrix.shape}")
    print(f"Saved matrix: {matrix_path}")
    print(f"Saved vectorizer: {vectorizer_path}")


def extract_global_features():
    print("\n" + "=" * 65)
    print("GLOBAL - TF-IDF FEATURE EXTRACTION")
    print("=" * 65)

    path = PROCESSED_DIR / "global_jobs_preprocessed.csv"
    df = pd.read_csv(path, low_memory=False)

    # Use global job titles
    text_data = df["job_title_clean"].fillna("")

    vectorizer = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),
        min_df=2,
        max_df=0.95,
        stop_words="english",
        strip_accents="unicode"
    )

    matrix = vectorizer.fit_transform(text_data)

    # Save sparse feature matrix
    matrix_path = FEATURE_DIR / "global_tfidf.npz"
    save_npz(matrix_path, matrix)

    # Save fitted vectorizer
    vectorizer_path = MODEL_DIR / "global_tfidf_vectorizer.joblib"
    joblib.dump(vectorizer, vectorizer_path)

    print(f"Total records: {matrix.shape[0]:,}")
    print(f"Extracted features: {matrix.shape[1]:,}")
    print(f"Non-zero values: {matrix.nnz:,}")
    print(f"Matrix shape: {matrix.shape}")
    print(f"Saved matrix: {matrix_path}")
    print(f"Saved vectorizer: {vectorizer_path}")


def main():
    extract_pakistan_features()
    extract_global_features()

    print("\n" + "=" * 65)
    print("FEATURE EXTRACTION COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
