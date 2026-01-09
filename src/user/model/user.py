from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class UserBase(SQLModel):
    account: str = Field(max_length=500)
    user_name: str = Field(max_length=500)
    pass_word: str = Field(max_length=500)

    steam_id: Optional[str] = Field(default=None, max_length=64, unique=True)
    steam_name: Optional[str] = Field(default=None, max_length=64)
    steam_avatar: Optional[str] = Field(default=None, max_length=255)

    phone: Optional[str] = Field(default=None, max_length=16, unique=True)
    role: int = Field(default=0, index=True)
    status: int = Field(default=0, index=True)

    last_login_time: Optional[datetime] = None
    last_login_ip: Optional[str] = Field(default=None, max_length=12)


class User(UserBase, table=True):
    __tablename__ = "user"

    id: Optional[int] = Field(default=None, primary_key=True)
    create_time: datetime = Field(default_factory=datetime.utcnow)
    update_time: datetime = Field(default_factory=datetime.utcnow)


class UserCreate(UserBase):
    pass


class UserUpdate(SQLModel):
    user_name: Optional[str] = None
    pass_word: Optional[str] = None
    steam_id: Optional[str] = None
    steam_name: Optional[str] = None
    steam_avatar: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[int] = None
    status: Optional[int] = None
    last_login_time: Optional[datetime] = None
    last_login_ip: Optional[str] = None


class UserRead(UserBase):
    id: int
    create_time: datetime
    update_time: datetime

