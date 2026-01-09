from datetime import datetime

from fastapi import HTTPException
from sqlmodel import Session, select

from map.model.map import Map, MapCreate, MapUpdate


def _dump(model):
    if hasattr(model, "model_dump"):
        return model.model_dump()
    return model.dict()


class MapService:
    def __init__(self, session: Session):
        self.session = session

    def create(self, payload: MapCreate) -> Map:
        item = Map(**_dump(payload))
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item

    def get(self, map_id: int) -> Map:
        item = self.session.get(Map, map_id)
        if not item:
            raise HTTPException(status_code=404, detail="地图不存在")
        return item

    def list(self, limit: int = 50, offset: int = 0) -> list[Map]:
        stmt = select(Map).order_by(Map.id.desc()).offset(offset).limit(limit)
        return list(self.session.exec(stmt).all())

    def update(self, map_id: int, payload: MapUpdate) -> Map:
        item = self.get(map_id)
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

    def delete(self, map_id: int) -> None:
        item = self.get(map_id)
        self.session.delete(item)
        self.session.commit()

