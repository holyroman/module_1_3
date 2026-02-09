"""
데이터베이스 연결 및 세션 관리
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.config import settings
from backend.models.base import Base

# 데이터베이스 엔진 생성
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {},
    echo=False  # SQL 쿼리 로깅 (디버그 시 True)
)

# 세션 로컬 생성
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """
    데이터베이스 세션 의존성

    FastAPI 의존성 주입으로 사용
    각 요청마다 새 세션을 생성하고 요청 종료 시 자동으로 닫음

    Yields:
        Session: SQLAlchemy 데이터베이스 세션

    Example:
        @app.get("/users")
        def get_users(db: Session = Depends(get_db)):
            return db.query(User).all()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    데이터베이스 초기화
    모든 테이블 생성
    """
    # 모든 모델을 임포트하여 Base.metadata에 등록
    from backend.models import User, SystemLog, SystemMetric

    # 테이블 생성
    Base.metadata.create_all(bind=engine)
