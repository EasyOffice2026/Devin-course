import os
import secrets
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    database_url: str = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'data' / 'course.db'}")
    jwt_secret: str = os.getenv("JWT_SECRET") or secrets.token_hex(32)
    jwt_algorithm: str = "HS256"
    jwt_expire_hours: int = 72
    admin_email: str = os.getenv("ADMIN_EMAIL", "admin@nexera.academy")
    admin_password: str = os.getenv("ADMIN_PASSWORD", "Admin@2026!")
    demo_student_email: str = os.getenv("DEMO_STUDENT_EMAIL", "student@nexera.academy")
    demo_student_password: str = os.getenv("DEMO_STUDENT_PASSWORD", "Student@2026!")

    model_config = SettingsConfigDict(
        env_file=(str(BASE_DIR / ".env"), ".env"),
        extra="ignore",
    )


settings = Settings()
