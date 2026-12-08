from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Models directory
MODEL_DIR = PROJECT_ROOT / "models" / "final"

# Reports directory
REPORT_DIR = PROJECT_ROOT / "reports" / "results"

# Processed datasets
PAKISTAN_DATA = PROCESSED_DATA_DIR / "pakistan_jobs_engineered.csv"
GLOBAL_DATA = PROCESSED_DATA_DIR / "global_jobs_engineered.csv"

# Final ML models
PAKISTAN_MODEL = MODEL_DIR / "pakistan_best_model.joblib"
GLOBAL_MODEL = MODEL_DIR / "global_best_model.joblib"