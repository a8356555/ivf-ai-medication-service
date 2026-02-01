from fastapi import APIRouter
from app.api.v1.endpoints import prediction, feedback

api_router = APIRouter()
api_router.include_router(prediction.router, prefix="/predict", tags=["predictions"])
api_router.include_router(feedback.router, prefix="/active-learning/feedback", tags=["active-learning"])
