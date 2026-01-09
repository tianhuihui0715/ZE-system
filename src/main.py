from app.core.app import create_app
from app.core.db import init_db


init_db()
app = create_app()
