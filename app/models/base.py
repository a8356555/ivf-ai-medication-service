from abc import ABC, abstractmethod
from typing import Any, Dict

class MLModel(ABC):
    """Abstract base class for all IVF prediction models."""
    
    def __init__(self, model_path: str = None):
        self.model_path = model_path
        self._model = None
        self.version = "0.0.1"

    @abstractmethod
    def load(self) -> None:
        """Load model artifacts from disk (or mock them)."""
        pass

    @abstractmethod
    def predict(self, input_data: Any) -> Dict[str, Any]:
        """Generate prediction from input data."""
        pass
