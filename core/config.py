from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./workshop.db"
    SECRET_KEY: str = "secret"
    DEBUG: bool = True

    class Config:
        env_file = ".env"

settings = Settings()
