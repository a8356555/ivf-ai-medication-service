from fastapi import APIRouter
from app.api.v1.endpoints import prediction, feedback, trigger, scheduling

api_router = APIRouter()
api_router.include_router(prediction.router, prefix="/predict", tags=["predictions"])
api_router.include_router(trigger.router, prefix="/predict/trigger", tags=["trigger-optimization"])
api_router.include_router(scheduling.router, prefix="/predict/next-visit", tags=["scheduling"])
api_router.include_router(feedback.router, prefix="/active-learning/feedback", tags=["active-learning"])
