"""
사용자 관련 스키마
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """사용자 기본 스키마"""
    username: str = Field(..., min_length=3, max_length=50, description="사용자명")
    email: Optional[EmailStr] = Field(None, description="이메일 주소")


class UserCreate(UserBase):
    """사용자 생성 스키마"""
    password: str = Field(..., min_length=6, description="비밀번호 (최소 6자)")


class UserLogin(BaseModel):
    """사용자 로그인 스키마"""
    username: str = Field(..., description="사용자명")
    password: str = Field(..., description="비밀번호")


class User(UserBase):
    """사용자 응답 스키마"""
    id: int = Field(..., description="사용자 ID")
    is_active: bool = Field(..., description="활성 상태")
    is_admin: bool = Field(..., description="관리자 권한")
    created_at: datetime = Field(..., description="생성 시간")

    class Config:
        from_attributes = True


class Token(BaseModel):
    """토큰 응답 스키마"""
    access_token: str = Field(..., description="JWT 액세스 토큰")
    token_type: str = Field(default="bearer", description="토큰 타입")


class TokenData(BaseModel):
    """토큰 데이터 스키마"""
    username: Optional[str] = Field(None, description="사용자명")
