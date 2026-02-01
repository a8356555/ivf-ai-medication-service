import random
from typing import Any, Dict
from app.models.base import MLModel

class DoseChangeClassifier(MLModel):
    """Predicts IF the dose needs to change."""
    def load(self):
        self._model = "MOCK_CLS"
    
    def predict(self, input_data: Any) -> Dict[str, Any]:
        # Mock Logic: If estradiol is too high/low relative to follicles
        context = input_data.context
        
        # Determine if E2 per follicle is out of range (Roughly 150-200 pg/mL per follicle is 'normal')
        total_follicles = context.follicle_count_10mm
        if total_follicles == 0:
            e2_per_follicle = 0
        else:
            e2_per_follicle = context.estradiol_level / total_follicles
            
        needs_change = False
        if e2_per_follicle > 300 or e2_per_follicle < 100:
            needs_change = True
            
        return {"should_change": needs_change, "probability": 0.85}

class DoseAdjustmentRegressor(MLModel):
    """Predicts HOW MUCH to change."""
    def load(self):
        self._model = "MOCK_REG"
        
    def predict(self, input_data: Any) -> Dict[str, Any]:
        # Mock Logic
        context = input_data.context
        current_dose = context.current_dose
        
        # Simple adjustment logic
        adjustment = 0.0
        if context.estradiol_level > 3000:
            adjustment = -75.0
        elif context.estradiol_level < 500 and context.follicle_count_10mm > 5:
            adjustment = +75.0
            
        return {"adjustment_amount": adjustment}
