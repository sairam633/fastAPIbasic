from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Employee Project Management API"
    app_env: str = "development"
    debug: bool = True
    database_url: str = "mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/employee_management"
    secret_key: str = "replace_with_secure_secret"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    frontend_url: str = "http://localhost:5173"

    refresh_cookie_name: str = "refresh_token"
    access_cookie_name: str = "access_token"
    access_token_cookie_secure: bool = Field(default=False)

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()


def get_frontend_origins() -> list[str]:
    return [origin.strip() for origin in settings.frontend_url.split(",") if origin.strip()]
