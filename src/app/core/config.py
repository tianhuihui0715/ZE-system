import os
from pathlib import Path


class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_from_source()
        return cls._instance

    def _init_from_source(self) -> None:
        self.database_url = "sqlite:///./dev.db"
        self.api_v1_prefix = "/api/v1"

        env_db = os.getenv("DATABASE_URL")
        env_prefix = os.getenv("API_V1_PREFIX")

        if env_db or env_prefix:
            if env_db:
                self.database_url = env_db
            if env_prefix:
                self.api_v1_prefix = env_prefix
            return

        config_path = Path(__file__).resolve().parents[2] / "config.yaml"
        if config_path.exists():
            import yaml

            raw = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
            self.database_url = ((raw.get("database") or {}).get("url")) or self.database_url
            self.api_v1_prefix = ((raw.get("app") or {}).get("api_v1_prefix")) or self.api_v1_prefix


settings = Settings()
