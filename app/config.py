import os

from pydantic import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./dev.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "devsecret")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24


settings = Settings()
