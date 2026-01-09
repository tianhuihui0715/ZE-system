from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class UserCollectionBase(SQLModel):
    user_id: int = Field(foreign_key="user.id", index=True)
    collection_type: int
    target_id: int


class UserCollection(UserCollectionBase, table=True):
    __tablename__ = "user_collection"

    id: Optional[int] = Field(default=None, primary_key=True)
    create_time: datetime = Field(default_factory=datetime.utcnow)


class UserCollectionCreate(UserCollectionBase):
    pass


class UserCollectionRead(UserCollectionBase):
    id: int
    create_time: datetime

