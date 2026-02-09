# Admin Dashboard API - module_1_3

## 프로젝트 개요

FastAPI와 JavaScript를 사용한 관리자 대시보드 시스템입니다.
JWT 인증과 세션 관리를 통해 안전한 사용자 인증을 제공하며,
파일별 스키마 관리 구조로 체계적인 데이터베이스 관리를 지원합니다.

## 기술 스택

### 백엔드
- **FastAPI** - 현대적인 Python 웹 프레임워크
- **SQLAlchemy** - ORM (Object-Relational Mapping)
- **Alembic** - 데이터베이스 마이그레이션
- **Pydantic** - 데이터 검증 및 설정 관리
- **JWT** - 토큰 기반 인증
- **bcrypt** - 비밀번호 해싱

### 프론트엔드
- **Vanilla JavaScript** (ES6 모듈)
- **Fetch API**
- **LocalStorage**

### 데이터베이스
- **SQLite** (개발용)
- PostgreSQL/MySQL 전환 가능

## 주요 기능

### 🔐 인증 시스템
- JWT 토큰 기반 인증
- 세션 관리 (다중 기기 지원)
- 역할 기반 권한 (Admin/User)
- bcrypt 비밀번호 해싱

### 📊 모니터링
- 실시간 시스템 통계
- 서버 상태 모니터링
- 최근 활동 내역
- 시스템 메트릭 수집

### 📝 로그 관리
- 로그 조회 및 필터링
- 페이지네이션
- 로그 생성/삭제 (관리자)

### 🔄 세션 관리
- 현재 세션 조회
- 세션 무효화
- 전체 로그아웃
- 세션 통계

## 파일별 스키마 관리

### 구조
\`\`\`
backend/
├── models/           # 데이터베이스 모델 (테이블별 파일)
│   ├── base.py       # Base 클래스
│   ├── user.py       # User 모델
│   ├── system_log.py # SystemLog 모델
│   └── system_metric.py # SystemMetric 모델
│
└── schemas/          # Pydantic 스키마 (도메인별 파일)
    ├── user.py       # User 스키마
    ├── system_log.py # SystemLog 스키마
    ├── system_metric.py # SystemMetric 스키마
    └── monitoring.py # Monitoring 스키마
\`\`\`

### 장점
- **모듈화**: 각 도메인별로 독립적인 파일
- **명확성**: 파일명으로 책임이 명확
- **확장성**: 새 테이블 추가 시 새 파일만 생성
- **유지보수**: 관련 코드가 한 곳에 모임

## 설치 및 실행

### 1. 의존성 설치
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 2. 데이터베이스 초기화
\`\`\`bash
python scripts/init_db.py
\`\`\`

### 3. 서버 실행
\`\`\`bash
python run_server.py
\`\`\`

### 4. 접속
- API: http://localhost:8000
- API 문서: http://localhost:8000/docs

## 로그인 정보

- **사용자명**: admin
- **비밀번호**: admin123

## API 엔드포인트

### 인증
- `POST /api/v1/auth/register` - 회원가입
- `POST /api/v1/auth/login` - 로그인
- `GET /api/v1/auth/me` - 현재 사용자 정보

### 모니터링
- `GET /api/v1/monitoring/stats` - 시스템 통계
- `GET /api/v1/monitoring/servers` - 서버 상태
- `GET /api/v1/monitoring/activity` - 최근 활동

### 로그
- `GET /api/v1/logs` - 로그 목록
- `POST /api/v1/logs` - 로그 생성 (관리자)
- `DELETE /api/v1/logs/{id}` - 로그 삭제 (관리자)

### 세션
- `GET /api/v1/sessions/me` - 현재 세션
- `DELETE /api/v1/sessions/me` - 로그아웃
- `GET /api/v1/sessions/admin/all` - 전체 세션 (관리자)

## 문서

- [SCHEMA_STRUCTURE.md](./SCHEMA_STRUCTURE.md) - 스키마 구조 상세 설명
- [PROJECT_COMPLETE.md](./PROJECT_COMPLETE.md) - 프로젝트 완성 보고서

## 라이선스

MIT License

## 작성자

Claude (Anthropic) - 2026-02-09
