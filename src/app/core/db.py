from sqlmodel import Session, SQLModel, create_engine

from app.core.config import settings


def _create_engine():
    if settings.database_url.startswith("sqlite"):
        return create_engine(
            settings.database_url,
            echo=False,
            connect_args={"check_same_thread": False},
        )
    return create_engine(settings.database_url, echo=False, pool_pre_ping=True)


engine = _create_engine()


def init_db() -> None:
    import common.model.file  # noqa: F401
    import map.model.map  # noqa: F401
    import user.model.user  # noqa: F401
    import user.model.user_collection  # noqa: F401

    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
