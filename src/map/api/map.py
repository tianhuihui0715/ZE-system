from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.core.db import get_session
from map.model.map import MapCreate, MapRead, MapUpdate
from map.service.map_service import MapService


router = APIRouter(prefix="/maps", tags=["maps"])


@router.post("", response_model=MapRead)
def create_map(payload: MapCreate, session: Session = Depends(get_session)):
    return MapService(session).create(payload)


@router.get("/{map_id}", response_model=MapRead)
def get_map(map_id: int, session: Session = Depends(get_session)):
    return MapService(session).get(map_id)


@router.get("", response_model=list[MapRead])
def list_maps(limit: int = 50, offset: int = 0, session: Session = Depends(get_session)):
    return MapService(session).list(limit=limit, offset=offset)


@router.put("/{map_id}", response_model=MapRead)
def update_map(map_id: int, payload: MapUpdate, session: Session = Depends(get_session)):
    return MapService(session).update(map_id, payload)


@router.delete("/{map_id}")
def delete_map(map_id: int, session: Session = Depends(get_session)):
    MapService(session).delete(map_id)
    return {"ok": True}
