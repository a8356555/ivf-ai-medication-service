import json
import uuid
from pathlib import Path
from fastapi import APIRouter, HTTPException

from app.schemas.feedback import FeedbackRequest, FeedbackResponse

router = APIRouter()

# Simple storage for the prototype (In real prod, this goes to DB/Data Lake)
FEEDBACK_FILE = Path("data/feedback_log.jsonl")

@router.post("/", response_model=FeedbackResponse)
async def submit_feedback(feedback: FeedbackRequest):
    """
    Submit actual clinical outcomes to improve model performance.
    Data is stored in `data/feedback_log.jsonl`.
    """
    try:
        feedback_entry = feedback.model_dump(mode="json")
        feedback_id = str(uuid.uuid4())
        feedback_entry["feedback_id"] = feedback_id
        
        # Ensure directory exists
        FEEDBACK_FILE.parent.mkdir(parents=True, exist_ok=True)
        
        with open(FEEDBACK_FILE, "a") as f:
            f.write(json.dumps(feedback_entry) + "\n")
            
        return FeedbackResponse(feedback_id=feedback_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
