from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "IVF AI Medication Service"
    API_V1_STR: str = "/api/v1"
    
    # Add model paths or other configs here
    # MODEL_PATH: str = "/path/to/models"

    model_config = SettingsConfigDict(case_sensitive=True)

settings = Settings()
