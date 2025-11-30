"""Conversation memory stub"""
from __future__ import annotations


class ConversationMemory:
    def __init__(self) -> None:
        self.history: list[tuple[str, str]] = []

    def add_turn(self, user: str, assistant: str) -> None:
        self.history.append((user, assistant))

    def get_recent(self, n: int = 5) -> list[tuple[str, str]]:
        return self.history[-n:]
