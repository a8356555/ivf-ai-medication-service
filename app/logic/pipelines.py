from typing import Any, Dict
from app.models.base import MLModel
from app.schemas.prediction import DoseAdjustmentRequest, DosePrediction
from app.models.wrappers.adjustment import DoseChangeClassifier, DoseAdjustmentRegressor
from app.models.wrappers.simple import StartingDosePredictor

class CascadingDoseAdjustment(MLModel):
    """
    Complex Workflow:
    1. Use Classifier to see IF dose needs adjustment.
    2. If YES, use Regressor to determine AMOUNT.
    3. If NO, return 0 adjustment.
    """
    def __init__(self):
        super().__init__()
        self.classifier = DoseChangeClassifier()
        self.regressor = DoseAdjustmentRegressor()

    def load(self):
        self.classifier.load()
        self.regressor.load()
        self.version = "1.0.0-pipeline"

    def predict(self, input_data: DoseAdjustmentRequest) -> DosePrediction:
        # Step 1: Check if change is needed
        cls_result = self.classifier.predict(input_data)
        
        should_change = cls_result["should_change"]
        new_dose = input_data.context.current_dose
        reasoning = "No dose change required (levels within range)."
        
        if should_change:
            # Step 2: Calculate adjustment
            reg_result = self.regressor.predict(input_data)
            adj_amount = reg_result["adjustment_amount"]
            new_dose += adj_amount
            reasoning = f"Dose adjusted by {adj_amount} IU based on E2/Follicle ratio."
            
        return DosePrediction(
            prediction_id="pred_adj_pipeline",
            model_version=self.version,
            recommended_dose=new_dose,
            unit="IU",
            reasoning=reasoning
        )

class AgeBasedStrategy(MLModel):
    """
    Strategy Pattern:
    Selects different models based on patient age group.
    """
    def __init__(self):
        super().__init__()
        self.young_model = StartingDosePredictor() # Mocking different models
        self.advanced_age_model = StartingDosePredictor() 

    def load(self):
        self.young_model.load()
        self.advanced_age_model.load()
        self.version = "1.0.0-router"

    def predict(self, input_data: Any) -> Any:
        # Router Logic
        if input_data.age > 35:
            # Maybe use a specific model trained on older patients
            print("Routing to Advanced Maternal Age Model")
            result = self.advanced_age_model.predict(input_data)
            result.reasoning = "[AMA Model] " + result.reasoning
            return result
        else:
            print("Routing to Standard/Young Patient Model")
            result = self.young_model.predict(input_data)
            result.reasoning = "[Standard Model] " + result.reasoning
            return result
