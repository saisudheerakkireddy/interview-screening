import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SQLITE_DB = PROJECT_ROOT / "interview_ai.db"
DEFAULT_DATABASE_URL = f"sqlite:///{DEFAULT_SQLITE_DB}"

class Settings(BaseSettings):
    PROJECT_NAME: str = "Interview AI Platform"
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    
    # WARNING: this fallback is for local development only.
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-only-secret-key-change-me")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Database Configuration
    DATABASE_URL: str = os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
    
    # Admin Credentials
    ADMIN_USERNAME: str = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD: str = os.getenv("ADMIN_PASSWORD", "password123")

    # CORS origins, comma-separated.
    CORS_ALLOW_ORIGINS: str = os.getenv(
        "CORS_ALLOW_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173",
    )
    
    # Gemini Configuration
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.CORS_ALLOW_ORIGINS.split(",") if origin.strip()]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        is_production = self.ENVIRONMENT.lower() == "production"
        if is_production and self.SECRET_KEY == "dev-only-secret-key-change-me":
            raise ValueError("SECRET_KEY must be set in production.")

settings = Settings()
