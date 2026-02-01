from typing import Optional
from pydantic import BaseModel, Field
from app.schemas.prediction import PatientProfile, PredictionBase

class TriggerInput(BaseModel):
    patient: PatientProfile
    current_estradiol: float = Field(..., description="E2 level on trigger day (pg/mL)")
    follicles_gt_11mm: int = Field(..., description="Number of follicles > 11mm")
    follicles_gt_17mm: int = Field(..., description="Number of follicles > 17mm")
    lh_level: Optional[float] = Field(None, description="Luteinizing Hormone level")

class TriggerPrediction(PredictionBase):
    trigger_type: str = Field(..., description="Type of medication: 'HCG', 'GnRH Agonist', 'Dual Trigger'")
    medication_name: str = Field(..., description="Commercial name e.g. 'Ovidrel', 'Lupron'")
    dose: str = Field(..., description="Dose string e.g. '250 mcg', '80 units'")
    hours_pre_retrieval: float = Field(36.0, description="Hours before oocyte retrieval")
    ohss_risk_assessment: str = Field(..., description="Brief risk summary")
