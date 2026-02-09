"""
시스템 메트릭 모델
시스템 성능 메트릭을 저장하는 테이블
"""
from sqlalchemy import Column, Integer, String, DateTime, Float
from sqlalchemy.sql import func

from backend.models.base import Base


class SystemMetric(Base):
    """
    시스템 메트릭 모델

    Attributes:
        id: 메트릭 ID (PK)
        timestamp: 측정 시간
        metric_name: 메트릭 이름
        metric_value: 메트릭 값
        unit: 측정 단위
        created_at: 레코드 생성 시간
    """
    __tablename__ = "system_metrics"
    __table_args__ = {'comment': '시스템 성능 메트릭'}

    id = Column(Integer, primary_key=True, index=True, comment='메트릭 ID')
    timestamp = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        index=True,
        comment='측정 시간'
    )
    metric_name = Column(
        String(100),
        nullable=False,
        index=True,
        comment='메트릭 이름 (cpu_usage, memory_usage 등)'
    )
    metric_value = Column(
        Float,
        nullable=False,
        comment='메트릭 값'
    )
    unit = Column(
        String(50),
        comment='측정 단위 (%, MB, ms 등)'
    )
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        comment='레코드 생성 시간'
    )

    def __repr__(self):
        return f"<SystemMetric(id={self.id}, name='{self.metric_name}', value={self.metric_value})>"
