from datetime import date, timedelta
from typing import Optional
from pydantic import BaseModel, Field
from app.schemas.prediction import PatientProfile, PredictionBase

class SchedulingInput(BaseModel):
    patient: PatientProfile
    cycle_day: int = Field(..., ge=1, description="Day of the cycle (Stimulation Day)")
    lead_follicle_size_mm: float = Field(..., description="Size of the largest follicle in mm")
    estradiol_level: float = Field(..., description="E2 level in pg/mL")
    progesterone_level: Optional[float] = Field(None, description="P4 level (optional)")

class SchedulingPrediction(PredictionBase):
    days_until_next_visit: int = Field(..., ge=1, le=5)
    visit_priority: str = Field(..., description="'ROUTINE', 'URGENT', 'CRITICAL'")
    explanation: str
    warning_flags: Optional[list[str]] = []
