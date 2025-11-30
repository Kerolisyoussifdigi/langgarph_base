"""Example AgentGraph workflow"""
from __future__ import annotations

from ..nodes.llm_node import LLMNode
from .base_graph import BaseGraph


class AgentGraph(BaseGraph):
    def __init__(self) -> None:
        super().__init__()
        # simple pipeline: LLM node only (stub)
        self.add_node(LLMNode())

    def run(self, prompt: str) -> str:
        return super().run(prompt)
