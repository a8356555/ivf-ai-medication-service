import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models.registry import model_registry

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture(scope="module", autouse=True)
def load_models():
    """Ensure models are loaded before tests."""
    model_registry.load_all_models()
