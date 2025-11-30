"""Retriever node stub for search/vector retrieval"""
from __future__ import annotations


class RetrieverNode:
    def __init__(self, index: str | None = None) -> None:
        self.index = index

    def process(self, query: str) -> list[str]:
        # Return dummy hits
        return [f"hit for: {query}"]
