from fastapi import APIRouter, HTTPException
from app.models.registry import model_registry
from app.schemas.trigger import TriggerInput, TriggerPrediction

router = APIRouter()

@router.post("/", response_model=TriggerPrediction)
async def predict_trigger(input_data: TriggerInput):
    """
    Recommend the optimal Trigger Shot (type, dose, timing) based on cycle metrics.
    Critical for OHSS prevention and oocyte maturity.
    """
    try:
        model = model_registry.get_model("trigger_optimizer")
        return model.predict(input_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
