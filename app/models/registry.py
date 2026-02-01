from typing import Dict
from app.models.base import MLModel
from app.models.wrappers.simple import StartingDosePredictor, OHSSRiskPredictor
from app.logic.pipelines import CascadingDoseAdjustment, AgeBasedStrategy
from app.logic.trigger import TriggerOptimizer
from app.logic.scheduling import AppointmentScheduler

class ModelRegistry:
    _models: Dict[str, MLModel] = {}

    @classmethod
    def load_all_models(cls):
        """Initialize and load all models into memory."""
        # Define available models
        models = {
            "starting_dose": StartingDosePredictor(),
            "ohss_risk": OHSSRiskPredictor(),
            "dose_adjustment": CascadingDoseAdjustment(),
            "start_dose_age_routed": AgeBasedStrategy(),
            "trigger_optimizer": TriggerOptimizer(),
            "appointment_scheduler": AppointmentScheduler(),
        }

        for name, model in models.items():
            model.load()
            cls._models[name] = model
            
    @classmethod
    def get_model(cls, name: str) -> MLModel:
        if name not in cls._models:
            raise KeyError(f"Model '{name}' not found in registry.")
        return cls._models[name]

model_registry = ModelRegistry()
