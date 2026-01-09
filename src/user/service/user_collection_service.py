from fastapi import HTTPException
from sqlmodel import Session, select

from user.model.user_collection import UserCollection, UserCollectionCreate


def _dump(model):
    if hasattr(model, "model_dump"):
        return model.model_dump()
    return model.dict()


class UserCollectionService:
    def __init__(self, session: Session):
        self.session = session

    def create(self, payload: UserCollectionCreate) -> UserCollection:
        item = UserCollection(**_dump(payload))
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item

    def get(self, collection_id: int) -> UserCollection:
        item = self.session.get(UserCollection, collection_id)
        if not item:
            raise HTTPException(status_code=404, detail="收藏不存在")
        return item

    def list_by_user(self, user_id: int, limit: int = 50, offset: int = 0) -> list[UserCollection]:
        stmt = (
            select(UserCollection)
            .where(UserCollection.user_id == user_id)
            .order_by(UserCollection.id.desc())
            .offset(offset)
            .limit(limit)
        )
        return list(self.session.exec(stmt).all())

    def delete(self, collection_id: int) -> None:
        item = self.get(collection_id)
        self.session.delete(item)
        self.session.commit()

