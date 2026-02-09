"""
시스템 로그 모델
시스템 로그 및 이벤트를 기록하는 테이블
"""
from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func

from backend.models.base import Base


class SystemLog(Base):
    """
    시스템 로그 모델

    Attributes:
        id: 로그 ID (PK)
        timestamp: 로그 발생 시간
        level: 로그 레벨 (info, warning, error)
        message: 로그 메시지
        source: 로그 발생 소스
        user_id: 관련 사용자 ID (선택)
        created_at: 레코드 생성 시간
    """
    __tablename__ = "system_logs"
    __table_args__ = {'comment': '시스템 로그 및 이벤트'}

    id = Column(Integer, primary_key=True, index=True, comment='로그 ID')
    timestamp = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        index=True,
        comment='로그 발생 시간'
    )
    level = Column(
        String(20),
        nullable=False,
        index=True,
        comment='로그 레벨 (info/warning/error)'
    )
    message = Column(
        Text,
        nullable=False,
        comment='로그 메시지'
    )
    source = Column(
        String(100),
        nullable=False,
        comment='로그 발생 소스'
    )
    user_id = Column(
        Integer,
        nullable=True,
        comment='관련 사용자 ID'
    )
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        comment='레코드 생성 시간'
    )

    def __repr__(self):
        return f"<SystemLog(id={self.id}, level='{self.level}', source='{self.source}')>"
