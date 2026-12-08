
from fastapi import APIRouter

from app.routes.overview import router as overview_router
from app.routes.job_demand import router as job_demand_router
from app.routes.salary import router as salary_router
from app.routes.skills import router as skills_router
from app.routes.market_analytics import router as market_analytics_router
from app.routes.prediction import router as prediction_router
from app.routes.evaluation import router as evaluation_router


api_router = APIRouter()

# Existing APIs
api_router.include_router(overview_router)
api_router.include_router(job_demand_router)
api_router.include_router(salary_router)
api_router.include_router(skills_router)
api_router.include_router(market_analytics_router)

# Machine Learning APIs
api_router.include_router(prediction_router)
api_router.include_router(evaluation_router)
