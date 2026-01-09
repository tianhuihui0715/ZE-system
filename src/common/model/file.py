from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class FileBase(SQLModel):
    file_name: str = Field(max_length=128)
    file_type: int = Field(index=True)
    file_ext: str = Field(max_length=16)
    file_size: int
    download_url: Optional[str] = Field(default=None, max_length=255)
    permission: int = 1
    download_count: int = 0
    upload_user_id: int = Field(foreign_key="user.id", index=True)


class File(FileBase, table=True):
    __tablename__ = "file"

    id: Optional[int] = Field(default=None, primary_key=True)
    upload_time: datetime = Field(default_factory=datetime.utcnow)


class FileCreate(FileBase):
    pass


class FileUpdate(SQLModel):
    file_name: Optional[str] = None
    file_type: Optional[int] = None
    file_ext: Optional[str] = None
    file_size: Optional[int] = None
    download_url: Optional[str] = None
    permission: Optional[int] = None
    download_count: Optional[int] = None
    upload_user_id: Optional[int] = None


class FileRead(FileBase):
    id: int
    upload_time: datetime

