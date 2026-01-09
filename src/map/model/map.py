from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class MapBase(SQLModel):
    name: str = Field(max_length=64)
    english_name: str = Field(max_length=128, unique=True)
    difficulty: int = Field(index=True)
    type: str = Field(max_length=64, index=True)
    tags: Optional[str] = Field(default=None, max_length=128)
    play_time: str = Field(max_length=32)
    status: int = Field(default=0, index=True)


class Map(MapBase, table=True):
    __tablename__ = "map"

    id: Optional[int] = Field(default=None, primary_key=True)
    create_time: datetime = Field(default_factory=datetime.utcnow)
    update_time: datetime = Field(default_factory=datetime.utcnow)


class MapCreate(MapBase):
    pass


class MapUpdate(SQLModel):
    name: Optional[str] = None
    english_name: Optional[str] = None
    difficulty: Optional[int] = None
    type: Optional[str] = None
    tags: Optional[str] = None
    play_time: Optional[str] = None
    status: Optional[int] = None


class MapRead(MapBase):
    id: int
    create_time: datetime
    update_time: datetime

