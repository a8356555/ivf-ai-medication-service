import logging
import random
from typing import Any, Dict

from app.models.base import MLModel
from app.schemas.prediction import PatientProfile, DosePrediction, RiskPrediction

logger = logging.getLogger(__name__)

class StartingDosePredictor(MLModel):
    def load(self) -> None:
        logger.info("Loading Starting Dose Model (Mock)...")
        self._model = "MOCK_RF_REGRESSOR"
        self.version = "1.0.0-mock"

    def predict(self, input_data: PatientProfile) -> DosePrediction:
        # Simple heuristic logic to mock a model
        base_dose = 150.0
        if input_data.bmi > 30:
            base_dose += 50
        if input_data.afc and input_data.afc < 10:
            base_dose += 75
        
        # Add some random noise to simulate ML variability
        final_dose = base_dose + random.uniform(-12.5, 12.5)
        
        return DosePrediction(
            prediction_id="pred_start_" + str(random.randint(1000, 9999)),
            model_version=self.version,
            recommended_dose=round(final_dose, 1),
            unit="IU",
            reasoning=f"Based on BMI {input_data.bmi} and AFC {input_data.afc}"
        )

class OHSSRiskPredictor(MLModel):
    def load(self) -> None:
        logger.info("Loading OHSS Risk Model (Mock)...")
        self._model = "MOCK_XGB_CLASSIFIER"
        self.version = "1.0.0-mock"
    
    def predict(self, input_data: PatientProfile) -> RiskPrediction:
        # Heuristic: High AFC + Young Age = High Risk
        risk_score = 0.2
        if input_data.afc and input_data.afc > 20:
            risk_score += 0.4
        if input_data.age < 30:
            risk_score += 0.2
            
        risk_level = "LOW"
        if risk_score > 0.7:
            risk_level = "HIGH"
        elif risk_score > 0.4:
            risk_level = "MEDIUM"
            
        return RiskPrediction(
            prediction_id="pred_ohss_" + str(random.randint(1000, 9999)),
            model_version=self.version,
            risk_level=risk_level,
            probability=round(min(risk_score, 0.99), 2),
            alert=(risk_level == "HIGH")
        )
