from datetime import datetime

from fastapi import HTTPException
from sqlmodel import Session, select

from user.model.user import User, UserCreate, UserUpdate


def _dump(model):
    if hasattr(model, "model_dump"):
        return model.model_dump()
    return model.dict()


class UserService:
    def __init__(self, session: Session):
        self.session = session

    def create(self, payload: UserCreate) -> User:
        item = User(**_dump(payload))
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item

    def get(self, user_id: int) -> User:
        item = self.session.get(User, user_id)
        if not item:
            raise HTTPException(status_code=404, detail="用户不存在")
        return item

    def list(self, limit: int = 50, offset: int = 0) -> list[User]:
        stmt = select(User).order_by(User.id.desc()).offset(offset).limit(limit)
        return list(self.session.exec(stmt).all())

    def update(self, user_id: int, payload: UserUpdate) -> User:
        item = self.get(user_id)
        if hasattr(payload, "model_dump"):
            data = payload.model_dump(exclude_unset=True)
        else:
            data = payload.dict(exclude_unset=True)
        for k, v in data.items():
            setattr(item, k, v)
        item.update_time = datetime.utcnow()
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item

    def delete(self, user_id: int) -> None:
        item = self.get(user_id)
        self.session.delete(item)
        self.session.commit()

