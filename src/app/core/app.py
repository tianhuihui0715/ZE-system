from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.web.routes import router as pages_router
from common.api.file import router as file_router
from map.api.map import router as map_router
from user.api.user import router as user_router
from user.api.user_collection import router as user_collection_router


def create_app() -> FastAPI:
    app = FastAPI(title="ZE Platform", openapi_url=f"{settings.api_v1_prefix}/openapi.json")
    app.include_router(pages_router)

    base_dir = Path(__file__).resolve().parents[2]
    static_dir = base_dir / "static"
    static_dir.mkdir(parents=True, exist_ok=True)
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

    api = FastAPI()
    api.include_router(user_router)
    api.include_router(user_collection_router)
    api.include_router(file_router)
    api.include_router(map_router)
    app.mount(settings.api_v1_prefix, api)
    return app
