from fastapi import APIRouter, HTTPException, Depends
from app.schemas.prediction import (
    StartingDoseRequest, 
    DoseAdjustmentRequest, 
    DosePrediction, 
    RiskPrediction
)
from app.models.registry import model_registry

router = APIRouter()

@router.post("/starting-dose", response_model=DosePrediction)
async def predict_starting_dose(request: StartingDoseRequest):
    """
    Predict the starting medication dose for a new IVF cycle.
    Uses age-based routing logic (Complex Workflow).
    """
    try:
        # Use the age-routed strategy
        model = model_registry.get_model("start_dose_age_routed")
        # Extract patient profile from request
        prediction = model.predict(request.patient)
        return prediction
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/dose-adjustment", response_model=DosePrediction)
async def predict_dose_adjustment(request: DoseAdjustmentRequest):
    """
    Predict dose adjustment during a cycle.
    Uses Cascading Workflow (Classifier -> Regressor).
    """
    try:
        model = model_registry.get_model("dose_adjustment")
        prediction = model.predict(request)
        return prediction
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/ohss-risk", response_model=RiskPrediction)
async def predict_ohss_risk(request: StartingDoseRequest):
    """
    Predict the risk of OHSS.
    """
    try:
        model = model_registry.get_model("ohss_risk")
        prediction = model.predict(request.patient)
        return prediction
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
