"""Chatbot pipeline example"""
from __future__ import annotations

from .base_graph import BaseGraph


class ChatGraph(BaseGraph):
    def __init__(self) -> None:
        super().__init__()

    def run(self, message: str) -> str:
        return f"Echo: {message}"
