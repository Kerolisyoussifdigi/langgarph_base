"""Pydantic models for messages, states, configs"""
from __future__ import annotations

from pydantic import BaseModel


class Message(BaseModel):
    role: str
    content: str


class Config(BaseModel):
    name: str
    version: str
