# config.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Define variables and their data types
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256" # Provides a default value if missing
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Tell Pydantic to read directly from your .env file
    model_config = SettingsConfigDict(env_file=".env")

# Instantiate the settings object to use elsewhere
settings = Settings()