# 데이터베이스 파일별 스키마 관리 구조

## 📁 프로젝트 구조

```
backend/
├── models/                 # 데이터베이스 모델 (각 테이블별 파일)
│   ├── __init__.py        # 모델 통합
│   ├── base.py            # Base 클래스
│   ├── user.py            # User 모델
│   ├── system_log.py      # SystemLog 모델
│   └── system_metric.py   # SystemMetric 모델
│
├── schemas/               # Pydantic 스키마 (각 도메인별 파일)
│   ├── __init__.py        # 스키마 통합
│   ├── user.py            # User 스키마
│   ├── system_log.py      # SystemLog 스키마
│   ├── system_metric.py   # SystemMetric 스키마
│   └── monitoring.py      # Monitoring 스키마
│
├── routers/               # API 라우터 (각 기능별 파일)
│   ├── __init__.py
│   ├── auth.py            # 인증 API
│   ├── monitoring.py      # 모니터링 API
│   ├── logs.py            # 로그 API
│   └── sessions.py        # 세션 API
│
├── config.py              # 설정 관리
├── database.py            # DB 연결 및 세션
├── auth.py                # JWT 인증 로직
├── session.py             # 세션 관리
└── main.py                # FastAPI 앱
```

## 🗂️ 모델 관리 (models/)

### base.py
- SQLAlchemy Base 클래스 정의
- 모든 모델이 상속받는 기본 클래스

### user.py
- **테이블**: users
- **필드**: id, username, email, hashed_password, is_active, is_admin, created_at, updated_at
- **관계**: SystemLog에서 참조 가능 (user_id)
- **인덱스**: username, email
- **제약**: username, email UNIQUE

### system_log.py
- **테이블**: system_logs
- **필드**: id, timestamp, level, message, source, user_id, created_at
- **레벨**: info, warning, error
- **인덱스**: timestamp, level
- **용도**: 시스템 이벤트 및 로그 기록

### system_metric.py
- **테이블**: system_metrics
- **필드**: id, timestamp, metric_name, metric_value, unit, created_at
- **인덱스**: timestamp, metric_name
- **용도**: 시스템 성능 메트릭 저장

## 📋 스키마 관리 (schemas/)

### user.py
- **UserBase**: username, email
- **UserCreate**: + password
- **UserLogin**: username, password
- **User**: + id, is_active, is_admin, created_at
- **Token**: access_token, token_type
- **TokenData**: username (JWT 페이로드)

### system_log.py
- **SystemLogBase**: level, message, source
- **SystemLogCreate**: (동일)
- **SystemLog**: + id, timestamp, user_id

### system_metric.py
- **SystemMetricBase**: metric_name, metric_value, unit
- **SystemMetricCreate**: (동일)
- **SystemMetric**: + id, timestamp

### monitoring.py
- **MonitoringStats**: 시스템 통계
- **ServerStatus**: 서버 상태
- **RecentActivity**: 최근 활동

## 🔄 파일별 스키마 관리의 장점

### 1. 모듈화
- 각 도메인별로 파일 분리
- 독립적인 수정 및 유지보수
- 코드 충돌 최소화

### 2. 명확성
- 파일명으로 책임 명확
- 관련 스키마가 한 곳에 모임
- 코드 탐색 용이

### 3. 확장성
- 새 테이블 추가 시 새 파일 생성
- 기존 코드에 영향 없음
- 점진적 확장 가능

### 4. 테스트 용이성
- 각 모델/스키마 독립적 테스트
- Mock 객체 생성 간편
- 단위 테스트 작성 쉬움

### 5. 문서화
- 파일 단위 docstring
- 각 필드에 description
- API 문서 자동 생성

## 📐 설계 원칙

### Single Responsibility Principle (SRP)
- 각 파일은 하나의 책임만
- user.py → User 관련 모든 것
- system_log.py → SystemLog 관련 모든 것

### Don't Repeat Yourself (DRY)
- 공통 로직은 base.py에
- 재사용 가능한 스키마 Base 클래스
- Mixin 패턴 활용 가능

### Open/Closed Principle (OCP)
- 확장에 열려있음 (새 파일 추가)
- 수정에 닫혀있음 (기존 파일 변경 최소)

## 🔗 파일 간 관계

```
models/__init__.py
    ↓ imports
user.py, system_log.py, system_metric.py
    ↓ inherits
base.py (Base class)

schemas/__init__.py
    ↓ imports
user.py, system_log.py, system_metric.py, monitoring.py
    ↓ uses
pydantic.BaseModel

routers/
    ↓ uses
models/ + schemas/
    ↓ uses
database.py (get_db)
```

## 🎯 사용 예시

### 새 모델 추가 시

1. **models/new_model.py** 생성
```python
from backend.models.base import Base
from sqlalchemy import Column, Integer, String

class NewModel(Base):
    __tablename__ = "new_table"
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
```

2. **models/__init__.py** 업데이트
```python
from backend.models.new_model import NewModel
__all__ = [..., "NewModel"]
```

3. **schemas/new_model.py** 생성
```python
from pydantic import BaseModel

class NewModelBase(BaseModel):
    name: str

class NewModel(NewModelBase):
    id: int
    class Config:
        from_attributes = True
```

4. **schemas/__init__.py** 업데이트
```python
from backend.schemas.new_model import NewModel, NewModelBase
__all__ = [..., "NewModel", "NewModelBase"]
```

5. **Alembic 마이그레이션 생성**
```bash
alembic revision --autogenerate -m "Add new_model table"
alembic upgrade head
```

## 📊 마이그레이션 관리

### Alembic 버전 관리
```
alembic/versions/
├── 001_initial_migration.py
├── 002_add_user_email_index.py
└── 003_add_metrics_table.py
```

### 마이그레이션 명령
```bash
# 새 마이그레이션 생성
alembic revision --autogenerate -m "설명"

# 적용
alembic upgrade head

# 롤백
alembic downgrade -1

# 현재 버전 확인
alembic current

# 마이그레이션 히스토리
alembic history
```

## 🔐 보안 고려사항

### 모델 레벨
- 비밀번호 해싱 (passlib + bcrypt)
- 민감 정보 별도 테이블 분리
- 소프트 삭제 (deleted_at 필드)

### 스키마 레벨
- 입력 검증 (Pydantic validators)
- 출력 필터링 (exclude password)
- 타입 안전성 (strict types)

## 📈 성능 최적화

### 인덱스 전략
- 자주 조회되는 필드에 인덱스
- 복합 인덱스 고려
- EXPLAIN 쿼리 분석

### 쿼리 최적화
- N+1 문제 방지 (joinedload)
- 페이지네이션 적용
- 캐싱 전략 (Redis)

## 🧪 테스트 구조

```
tests/
├── test_models/
│   ├── test_user.py
│   ├── test_system_log.py
│   └── test_system_metric.py
├── test_schemas/
│   ├── test_user.py
│   └── test_system_log.py
└── test_routers/
    ├── test_auth.py
    └── test_monitoring.py
```

## 📚 참고 자료

- SQLAlchemy 문서: https://docs.sqlalchemy.org/
- Pydantic 문서: https://docs.pydantic.dev/
- Alembic 문서: https://alembic.sqlalchemy.org/
- FastAPI 문서: https://fastapi.tiangolo.com/
