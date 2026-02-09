"""
시스템 로그 관련 스키마
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class SystemLogBase(BaseModel):
    """시스템 로그 기본 스키마"""
    level: str = Field(..., pattern="^(info|warning|error)$", description="로그 레벨")
    message: str = Field(..., description="로그 메시지")
    source: str = Field(..., description="로그 발생 소스")


class SystemLogCreate(SystemLogBase):
    """시스템 로그 생성 스키마"""
    pass


class SystemLog(SystemLogBase):
    """시스템 로그 응답 스키마"""
    id: int = Field(..., description="로그 ID")
    timestamp: datetime = Field(..., description="로그 발생 시간")
    user_id: Optional[int] = Field(None, description="관련 사용자 ID")

    class Config:
        from_attributes = True
