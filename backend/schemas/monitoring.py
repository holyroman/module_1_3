"""
모니터링 관련 스키마
"""
from typing import Optional
from pydantic import BaseModel, Field


class MonitoringStats(BaseModel):
    """모니터링 통계 스키마"""
    active_users: int = Field(..., description="활성 사용자 수")
    server_load: float = Field(..., description="서버 부하 (%)")
    api_requests: int = Field(..., description="API 요청 수")
    error_count: int = Field(..., description="에러 수")


class ServerStatus(BaseModel):
    """서버 상태 스키마"""
    name: str = Field(..., description="서버 이름")
    status: str = Field(..., description="서버 상태 (online/warning/offline)")
    load: Optional[float] = Field(None, description="서버 부하 (%)")


class RecentActivity(BaseModel):
    """최근 활동 스키마"""
    time: str = Field(..., description="활동 시간")
    message: str = Field(..., description="활동 메시지")
    user_id: Optional[int] = Field(None, description="관련 사용자 ID")
