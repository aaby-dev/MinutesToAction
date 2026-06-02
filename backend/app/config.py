from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    anthropic_api_key: str = ""
    database_url: str = "sqlite:///./minutes_to_action.db"

    smtp_host: str = "localhost"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = "noreply@minutestoaction.local"
    smtp_use_tls: bool = True

    reminder_interval_hours: int = 24
    app_base_url: str = "http://localhost:8000"


settings = Settings()
