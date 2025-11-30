"""Configuration helpers and env handling"""
from __future__ import annotations

import os
from typing import Any, Dict

from pydantic import BaseSettings


class Settings(BaseSettings):
    env: str = "development"
    openai_api_key: str | None = None
    vector_db_url: str | None = None

    class Config:
        env_file = ".env"


settings = Settings()


def as_dict() -> Dict[str, Any]:
    return settings.dict()
