"""
사용자 모델
사용자 계정 정보를 관리하는 테이블
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func

from backend.models.base import Base


class User(Base):
    """
    사용자 모델

    Attributes:
        id: 사용자 고유 ID (PK)
        username: 사용자명 (유니크)
        email: 이메일 주소 (유니크, 선택)
        hashed_password: 해시된 비밀번호
        is_active: 활성 상태
        is_admin: 관리자 권한
        created_at: 생성 시간
        updated_at: 수정 시간
    """
    __tablename__ = "users"
    __table_args__ = {'comment': '사용자 계정 정보'}

    id = Column(Integer, primary_key=True, index=True, comment='사용자 ID')
    username = Column(
        String(50),
        unique=True,
        index=True,
        nullable=False,
        comment='사용자명'
    )
    email = Column(
        String(100),
        unique=True,
        index=True,
        comment='이메일 주소'
    )
    hashed_password = Column(
        String(255),
        nullable=False,
        comment='해시된 비밀번호'
    )
    is_active = Column(
        Boolean,
        default=True,
        comment='활성 상태'
    )
    is_admin = Column(
        Boolean,
        default=False,
        comment='관리자 권한'
    )
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        comment='생성 시간'
    )
    updated_at = Column(
        DateTime(timezone=True),
        onupdate=func.now(),
        comment='수정 시간'
    )

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', is_admin={self.is_admin})>"
