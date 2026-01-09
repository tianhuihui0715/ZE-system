from fastapi import HTTPException
from sqlmodel import Session, select

from common.model.file import File, FileCreate, FileUpdate


def _dump(model):
    if hasattr(model, "model_dump"):
        return model.model_dump()
    return model.dict()


class FileService:
    def __init__(self, session: Session):
        self.session = session

    def create(self, payload: FileCreate) -> File:
        item = File(**_dump(payload))
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item

    def get(self, file_id: int) -> File:
        item = self.session.get(File, file_id)
        if not item:
            raise HTTPException(status_code=404, detail="文件不存在")
        return item

    def list(self, limit: int = 50, offset: int = 0) -> list[File]:
        stmt = select(File).order_by(File.id.desc()).offset(offset).limit(limit)
        return list(self.session.exec(stmt).all())

    def update(self, file_id: int, payload: FileUpdate) -> File:
        item = self.get(file_id)
        if hasattr(payload, "model_dump"):
            data = payload.model_dump(exclude_unset=True)
        else:
            data = payload.dict(exclude_unset=True)
        for k, v in data.items():
            setattr(item, k, v)
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item

    def delete(self, file_id: int) -> None:
        item = self.get(file_id)
        self.session.delete(item)
        self.session.commit()

