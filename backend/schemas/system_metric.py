"""
시스템 메트릭 관련 스키마
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class SystemMetricBase(BaseModel):
    """시스템 메트릭 기본 스키마"""
    metric_name: str = Field(..., description="메트릭 이름")
    metric_value: float = Field(..., description="메트릭 값")
    unit: Optional[str] = Field(None, description="측정 단위")


class SystemMetricCreate(SystemMetricBase):
    """시스템 메트릭 생성 스키마"""
    pass


class SystemMetric(SystemMetricBase):
    """시스템 메트릭 응답 스키마"""
    id: int = Field(..., description="메트릭 ID")
    timestamp: datetime = Field(..., description="측정 시간")

    class Config:
        from_attributes = True
