from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.core.db import get_session
from user.model.user_collection import UserCollectionCreate, UserCollectionRead
from user.service.user_collection_service import UserCollectionService


router = APIRouter(prefix="/user-collections", tags=["user-collections"])


@router.post("", response_model=UserCollectionRead)
def create_collection(payload: UserCollectionCreate, session: Session = Depends(get_session)):
    return UserCollectionService(session).create(payload)


@router.get("/{collection_id}", response_model=UserCollectionRead)
def get_collection(collection_id: int, session: Session = Depends(get_session)):
    return UserCollectionService(session).get(collection_id)


@router.get("", response_model=list[UserCollectionRead])
def list_user_collections(user_id: int, limit: int = 50, offset: int = 0, session: Session = Depends(get_session)):
    return UserCollectionService(session).list_by_user(user_id=user_id, limit=limit, offset=offset)


@router.delete("/{collection_id}")
def delete_collection(collection_id: int, session: Session = Depends(get_session)):
    UserCollectionService(session).delete(collection_id)
    return {"ok": True}
