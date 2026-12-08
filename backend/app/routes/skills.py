
import re
import pandas as pd

from fastapi import APIRouter, HTTPException, Query

from app.config import PAKISTAN_DATA, GLOBAL_DATA

router = APIRouter(
    prefix="/api/skills",
    tags=["Skills Intelligence"]
)


SKILLS = {
    "Python": [r"\bpython\b"],
    "JavaScript": [r"\bjavascript\b"],
    "TypeScript": [r"\btypescript\b"],
    "React": [r"\breact(?:\.js)?\b"],
    "Node.js": [r"\bnode(?:\.js)?\b"],
    "FastAPI": [r"\bfastapi\b"],
    "Django": [r"\bdjango\b"],
    "Flask": [r"\bflask\b"],
    "SQL": [r"\bsql\b"],
    "MySQL": [r"\bmysql\b"],
    "PostgreSQL": [r"\bpostgresql\b"],
    "MongoDB": [r"\bmongodb\b"],
    "Machine Learning": [r"\bmachine learning\b"],
    "Deep Learning": [r"\bdeep learning\b"],
    "Artificial Intelligence": [r"\bartificial intelligence\b"],
    "Data Science": [r"\bdata science\b"],
    "Pandas": [r"\bpandas\b"],
    "NumPy": [r"\bnumpy\b"],
    "Scikit-learn": [r"\bscikit.learn\b", r"\bsklearn\b"],
    "TensorFlow": [r"\btensorflow\b"],
    "PyTorch": [r"\bpytorch\b"],
    "NLP": [r"\bnatural language processing\b", r"\bnlp\b"],
    "AWS": [r"\baws\b", r"\bamazon web services\b"],
    "Azure": [r"\bazure\b"],
    "Docker": [r"\bdocker\b"],
    "Kubernetes": [r"\bkubernetes\b"],
    "Git": [r"\bgit\b"],
    "GitHub": [r"\bgithub\b"],
    "HTML": [r"\bhtml5?\b"],
    "CSS": [r"\bcss3?\b"],
    "PHP": [r"\bphp\b"],
    "Java": [r"\bjava\b"],
    "C++": [r"\bc\+\+\b"],
    "C#": [r"\bc#\b"],
    "Excel": [r"\bexcel\b"],
    "Power BI": [r"\bpower bi\b"],
    "Tableau": [r"\btableau\b"],
    "Communication": [r"\bcommunication skills\b"],
    "Project Management": [r"\bproject management\b"],
    "Leadership": [r"\bleadership\b"]
}


def analyze_skills(df, market):

    # Pakistan: job title + job description
    if market == "pakistan":

        if "JD" not in df.columns:
            raise ValueError(
                "Pakistan job description column (JD) not found."
            )

        title_column = (
            "job_title_clean"
            if "job_title_clean" in df.columns
            else "Job Name"
        )

        descriptions = (
            df[title_column].fillna("").astype(str)
            + " "
            + df["JD"].fillna("").astype(str)
        )

        source = "Job title and job description"

    # Global: job title only
    else:

        title_column = (
            "job_title_clean"
            if "job_title_clean" in df.columns
            else "title"
        )

        if title_column not in df.columns:
            raise ValueError("Global job title column not found.")

        descriptions = df[title_column].fillna("").astype(str)

        source = "Job title only"

    total_records = len(descriptions)
    skill_counts = {}

    for skill, patterns in SKILLS.items():

        count = 0

        for description in descriptions:

            text = description.lower()

            if any(
                re.search(pattern, text, flags=re.IGNORECASE)
                for pattern in patterns
            ):
                count += 1

        if count > 0:
            skill_counts[skill] = count

    results = []

    for skill, count in sorted(
        skill_counts.items(),
        key=lambda item: item[1],
        reverse=True
    ):

        percentage = (
            count / total_records * 100
            if total_records else 0
        )

        results.append({
            "skill": skill,
            "job_count": int(count),
            "demand_percentage": round(percentage, 2)
        })

    return results, total_records, source


@router.get("/")
def get_skills(
    market: str = Query(
        default="pakistan",
        pattern="^(pakistan|global)$"
    ),
    limit: int = Query(
        default=20,
        ge=1,
        le=50
    )
):

    file_path = (
        PAKISTAN_DATA
        if market == "pakistan"
        else GLOBAL_DATA
    )

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail=f"{market} dataset not found."
        )

    try:

        df = pd.read_csv(file_path)

        results, total_records, source = analyze_skills(
            df,
            market
        )

        return {
            "status": "success",
            "market": market,
            "total_jobs": int(len(df)),
            "analyzed_records": int(total_records),
            "analysis_source": source,
            "total_skills_found": len(results),
            "top_skills": results[:limit],
            "note": (
                "Skill demand is based on predefined keyword matching. "
                "It is not semantic skill extraction."
            )
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Skills analysis failed: {str(error)}"
        )
