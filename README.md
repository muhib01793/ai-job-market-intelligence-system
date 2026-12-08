# AI Job Market Intelligence System

An AI-powered job market analytics platform that analyzes Pakistan and Global job market datasets using Data Science, Machine Learning, Python, FastAPI and React.

## 1. Project Overview

The AI Job Market Intelligence System analyzes job posting datasets to discover employment patterns, job demand, salary information, required skills and workplace trends.

The system provides an interactive analytics dashboard and machine learning predictions for two markets:

- Pakistan Job Market
- Global Job Market

## 2. Main Features

### Data Science
- Dataset loading and understanding
- Data quality assessment
- Exploratory Data Analysis (EDA)
- Data cleaning and preprocessing
- Feature extraction and engineering
- Feature selection and validation

### Machine Learning
- Multiple classification algorithms
- TF-IDF text feature extraction
- Cross-validation
- Hyperparameter tuning
- Model comparison and evaluation
- Model serialization using Joblib

### Analytics Dashboard
- Total job records
- Job demand by title
- City and country distribution
- Department analysis
- Employment type distribution
- Salary intelligence
- Skills demand analysis
- Monthly and yearly posting trends

### Machine Learning Predictions
- Pakistan job category prediction
- Global workplace type prediction

## 3. Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, JavaScript |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn, Joblib |
| Backend | FastAPI, Uvicorn |
| Frontend | React.js, Vite |
| Styling | Tailwind CSS |
| Frontend Charts | Recharts |
| API Communication | Axios |
| Backend Testing | Python smoke tests |
| Frontend E2E Testing | Playwright |

## 4. Dataset Information

### Pakistan Dataset

- Original records: 6,680
- Records after duplicate removal: 5,625
- Coverage period: December 2019 – March 2021
- Source: Open Data Pakistan
- License: ODbL

### Global Dataset

- Original records: 25,000
- Records after duplicate removal: 24,988
- Coverage in the analyzed sample: 2026
- Source: Hugging Face — Career Site Job Postings Sample
- License: CC BY-NC-SA 4.0

The two datasets have different structures and coverage periods. Their records are analyzed separately rather than being treated as one comparable time series.

## 5. Machine Learning Results

### Pakistan Model

- Best selected model: SGD Classifier
- Input: Job title and job description
- Target: Job category
- Classes: Gallery Job, Hot Job, Premium Job

| Metric | Test Result |
|---|---:|
| Accuracy | 77.58% |
| Macro Precision | 76.33% |
| Macro Recall | 60.15% |
| Macro F1 | 64.28% |

### Global Model

- Best selected model: Logistic Regression
- Input: Job title
- Target: Workplace category
- Classes: Hybrid, Onsite, Remote

| Metric | Test Result |
|---|---:|
| Accuracy | 63.20% |
| Macro Precision | 56.88% |
| Macro Recall | 58.64% |
| Macro F1 | 56.89% |

These results are from the saved model evaluation. They are experimental results on the available datasets and do not guarantee real-world prediction accuracy.

## 6. Project Architecture

```text
CSV Datasets
     |
     v
Data Loading
     |
     v
Data Quality Assessment
     |
     v
EDA and Visualization
     |
     v
Data Cleaning
     |
     v
Preprocessing
     |
     v
Feature Engineering
     |
     v
Machine Learning
     |
     v
Model Evaluation
     |
     v
Saved ML Models
     |
     v
FastAPI Backend
     |
     v
React Dashboard
     |
     v
Job Market Intelligence
```

## 7. Project Structure

```text
ai-job-market-intelligence/
|
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── ml/
│   │   ├── config.py
│   │   └── main.py
│   ├── tests/
│   └── requirements.txt
|
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── hooks/
│   │   ├── layouts/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── tests/
│   ├── playwright.config.js
│   └── package.json
|
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── external/
|
├── models/
│   ├── final/
│   └── vectorizers/
|
├── reports/
│   ├── figures/
│   └── results/
|
├── src/
├── docs/
├── README.md
└── .gitignore
```

## 8. Installation and Setup

### Requirements

- Python 3.12
- Node.js 22 or compatible version
- npm
- Git

### Backend Setup

Open terminal:

```cmd
cd backend
```

Create a virtual environment for a fresh installation:

```cmd
python -m venv venv
```

Activate it:

```cmd
venv\Scripts\activate
```

Install dependencies:

```cmd
python -m pip install -r requirements.txt
```

Start FastAPI:

```cmd
python -m uvicorn app.main:app --reload
```

Backend:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### Frontend Setup

Open another terminal:

```cmd
cd frontend
```

Install dependencies:

```cmd
npm install
```

Start React:

```cmd
npm run dev
```

Frontend:

http://localhost:5173

## 9. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Backend status |
| GET | /api/health | Health check |
| GET | /api/info | Project information |
| GET | /api/overview/ | Dashboard KPIs |
| GET | /api/job-demand/ | Job demand |
| GET | /api/salary/ | Salary analysis |
| GET | /api/skills/ | Skills intelligence |
| GET | /api/market-analytics/ | Market trends |
| GET | /api/evaluation/ | Model evaluation |
| POST | /api/predictions/ | ML predictions |

## 10. Testing

### Backend API Testing

Run from the backend folder while the server is running:

```cmd
python tests\smoke_test_api.py
```

Latest recorded result:

- Total tests: 16
- Passed: 16
- Failed: 0

### Frontend End-to-End Testing

Run from the frontend folder:

```cmd
npm run test:e2e
```

Latest recorded result:

- Total tests: 6
- Passed: 6
- Failed: 0

### Production Build

```cmd
npm run build
```

Production files are generated in:

```text
frontend/dist/
```

## 11. Important Limitations

- Pakistan dataset does not contain salary fields.
- Global salary records have missing values and multiple currencies and payment periods.
- Different currencies and salary periods are analyzed separately.
- Pakistan and Global datasets cover different periods.
- Skills intelligence uses predefined keyword matching rather than semantic extraction.
- Global skills analysis uses job titles, whereas Pakistan analysis uses titles and job descriptions.
- ML predictions are based on the training data and should not be treated as guaranteed outcomes.
- Dataset licenses and source attribution must be respected when redistributing or deploying the project.

## 12. Future Improvements

- Advanced NLP-based skill extraction
- More comprehensive job market datasets
- Additional prediction models
- Model monitoring and retraining
- Improved dashboard performance
- User authentication and access control
- Cloud deployment
- Automated CI/CD testing

## 13. Project Purpose

This project demonstrates an end-to-end Data Science and Machine Learning workflow integrated with a full-stack web application.

It combines data analysis, predictive modelling, REST API development, interactive visualization and automated testing into one system.