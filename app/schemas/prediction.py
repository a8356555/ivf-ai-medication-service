from typing import Optional, List
from pydantic import BaseModel, Field

# --- Shared Input Schemas ---

class PatientProfile(BaseModel):
    """Common patient features used for IVF predictions."""
    age: float = Field(..., ge=18, le=60, description="Patient age in years")
    bmi: float = Field(..., ge=10, le=60, description="Body Mass Index")
    amh: Optional[float] = Field(None, ge=0, description="Anti-Mullerian Hormone (ng/mL)")
    fsh: Optional[float] = Field(None, ge=0, description="Follicle Stimulating Hormone (IU/L)")
    afc: Optional[int] = Field(None, ge=0, description="Antral Follicle Count")
    previous_cycles: int = Field(0, ge=0, description="Number of previous IVF cycles")
    diagnosis_code: Optional[str] = Field(None, description="ICD code or internal diagnosis string")

class CycleContext(BaseModel):
    """Context for dose adjustment (e.g., current monitoring inputs)."""
    current_dose: float = Field(..., description="Current medication dose")
    estradiol_level: float = Field(..., description="E2 levels (pg/mL)")
    follicle_count_10mm: int = Field(0, description="Count of follicles > 10mm")
    follicle_count_14mm: int = Field(0, description="Count of follicles > 14mm")

# --- Specific Inputs ---

class StartingDoseRequest(BaseModel):
    patient: PatientProfile

class DoseAdjustmentRequest(BaseModel):
    patient: PatientProfile
    context: CycleContext

# --- Output Schemas ---

class PredictionBase(BaseModel):
    """Base schema for all prediction responses."""
    model_version: str = "v1.0"
    prediction_id: str

class DosePrediction(PredictionBase):
    recommended_dose: float
    unit: str = "IU"
    reasoning: Optional[str] = None

class RiskPrediction(PredictionBase):
    risk_level: str = "LOW"  # LOW, MEDIUM, HIGH
    probability: float = Field(..., ge=0.0, le=1.0)
    alert: bool = False
