from datetime import datetime
from typing import Optional, Any, Dict
from pydantic import BaseModel, Field

class FeedbackRequest(BaseModel):
    """
    Data payload for recording the actual outcome vs the prediction.
    Used for Active Learning and retrying models.
    """
    prediction_id: str = Field(..., description="ID of the original prediction")
    actual_outcome: Dict[str, Any] = Field(..., description="The actual result observed (e.g. {'dose_given': 150})")
    doctor_notes: Optional[str] = Field(None, description="Optional reasoning from the clinician")
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class FeedbackResponse(BaseModel):
    status: str = "received"
    feedback_id: str
