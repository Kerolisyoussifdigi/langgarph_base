"""Node responsible for LLM calls (stub)"""
from __future__ import annotations


class LLMNode:
    def __init__(self, model: str = "gpt-x") -> None:
        self.model = model

    def process(self, prompt: str) -> str:
        # Replace with actual call to LLM
        return f"[LLM:{self.model}] {prompt}"
