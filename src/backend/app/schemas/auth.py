"""Pydantic schemas for authentication requests and responses."""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class LoginRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    email: EmailStr
    password: str = Field(min_length=1)
    remember_me: bool = Field(default=False, alias="rememberMe")


class ChangePasswordRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    current_password: str = Field(alias="currentPassword")
    new_password: str = Field(alias="newPassword")


class ResetPasswordRequest(BaseModel):
    email: EmailStr


class UserPublic(BaseModel):
    model_config = ConfigDict(populate_by_name=True, from_attributes=True, ser_json_by_alias=True)

    id: str
    email: EmailStr
    display_name: str = Field(alias="displayName")
    roles: list[str]
    locale: str = "en"
    theme: str = "system"
    avatar_url: Optional[str] = Field(default=None, alias="avatarUrl")


class TokenResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True, ser_json_by_alias=True)

    access_token: str = Field(alias="accessToken")
    token_type: str = Field(default="bearer", alias="tokenType")
    user: UserPublic


class AccessTokenResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True, ser_json_by_alias=True)

    access_token: str = Field(alias="accessToken")
    token_type: str = Field(default="bearer", alias="tokenType")


class MessageResponse(BaseModel):
    success: bool = True
    message: str = "ok"
