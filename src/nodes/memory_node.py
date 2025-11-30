"""Memory node stub"""
from __future__ import annotations


class MemoryNode:
    def __init__(self) -> None:
        self.store = []

    def add(self, item: str) -> None:
        self.store.append(item)

    def process(self, data: str) -> str:
        self.add(data)
        return data
