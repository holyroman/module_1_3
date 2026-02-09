from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """애플리케이션 설정"""

    # 데이터베이스 설정
    DATABASE_URL: str = "sqlite:///./data/admin.db"

    # JWT 설정
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # API 설정
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Admin Dashboard API"

    class Config:
        env_file = ".env"


settings = Settings()
