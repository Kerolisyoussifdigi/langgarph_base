"""Very small vector store stub"""
from __future__ import annotations


class VectorStore:
    def __init__(self) -> None:
        self.vectors = []

    def add(self, id: str, vector: list[float]) -> None:
        self.vectors.append((id, vector))

    def search(self, vector: list[float], k: int = 5) -> list[str]:
        # return dummy ids
        return [vid for vid, _ in self.vectors][:k]
