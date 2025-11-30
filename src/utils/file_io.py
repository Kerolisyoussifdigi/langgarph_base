"""Small file IO helpers"""
from __future__ import annotations

from pathlib import Path


def read_text(path: str) -> str:
    return Path(path).read_text(encoding="utf8")


def write_text(path: str, data: str) -> None:
    Path(path).write_text(data, encoding="utf8")
