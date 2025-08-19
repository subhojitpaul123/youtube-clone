from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_URL: str
    JWT_SECRET: str = "change_me"
    JWT_ALG: str = "HS256"
    ACCESS_MIN: int = 30
    MEDIA_DIR: str = "backend/app/media"

    class Config:
        env_file = "backend/.env"

settings = Settings()
