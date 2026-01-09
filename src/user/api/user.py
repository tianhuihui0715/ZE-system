from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.core.db import get_session
from user.model.user import UserCreate, UserRead, UserUpdate
from user.service.user_service import UserService


router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserRead)
def create_user(payload: UserCreate, session: Session = Depends(get_session)):
    return UserService(session).create(payload)


@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, session: Session = Depends(get_session)):
    return UserService(session).get(user_id)


@router.get("", response_model=list[UserRead])
def list_users(limit: int = 50, offset: int = 0, session: Session = Depends(get_session)):
    return UserService(session).list(limit=limit, offset=offset)


@router.put("/{user_id}", response_model=UserRead)
def update_user(user_id: int, payload: UserUpdate, session: Session = Depends(get_session)):
    return UserService(session).update(user_id, payload)


@router.delete("/{user_id}")
def delete_user(user_id: int, session: Session = Depends(get_session)):
    UserService(session).delete(user_id)
    return {"ok": True}
