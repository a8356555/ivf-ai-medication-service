from fastapi import APIRouter, HTTPException
from app.models.registry import model_registry
from app.schemas.scheduling import SchedulingInput, SchedulingPrediction

router = APIRouter()

@router.post("/", response_model=SchedulingPrediction)
async def predict_next_visit(input_data: SchedulingInput):
    """
    Predict the optimal date for the next monitoring visit.
    Optimizes patient convenience while ensuring safety.
    """
    try:
        model = model_registry.get_model("appointment_scheduler")
        return model.predict(input_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
