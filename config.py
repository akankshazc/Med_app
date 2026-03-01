
# Import BaseSettings from pydantic_settings for environment variable management
from pydantic_settings import BaseSettings


# Settings class for application configuration using environment variables
class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: str
    DB_PASSWORD: str
    DB_USERNAME: str
    DB_NAME: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    class Config:
        env_file = ".env"


# Instantiate the settings object to be used throughout the application
settings = Settings()
