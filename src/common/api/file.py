from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.core.db import get_session
from common.model.file import FileCreate, FileRead, FileUpdate
from common.service.file_service import FileService


router = APIRouter(prefix="/files", tags=["files"])


@router.post("", response_model=FileRead)
def create_file(payload: FileCreate, session: Session = Depends(get_session)):
    return FileService(session).create(payload)


@router.get("/{file_id}", response_model=FileRead)
def get_file(file_id: int, session: Session = Depends(get_session)):
    return FileService(session).get(file_id)


@router.get("", response_model=list[FileRead])
def list_files(limit: int = 50, offset: int = 0, session: Session = Depends(get_session)):
    return FileService(session).list(limit=limit, offset=offset)


@router.put("/{file_id}", response_model=FileRead)
def update_file(file_id: int, payload: FileUpdate, session: Session = Depends(get_session)):
    return FileService(session).update(file_id, payload)


@router.delete("/{file_id}")
def delete_file(file_id: int, session: Session = Depends(get_session)):
    FileService(session).delete(file_id)
    return {"ok": True}
