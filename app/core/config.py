from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Lumiere API"
    debug: bool = True
    version: str = "1.0.0"

settings = Settings()