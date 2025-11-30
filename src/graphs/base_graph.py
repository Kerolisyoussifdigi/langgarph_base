"""Shared base graph utilities and classes"""
from __future__ import annotations

from typing import Any


class BaseGraph:
    def __init__(self) -> None:
        self.nodes: list[Any] = []

    def add_node(self, node: Any) -> None:
        self.nodes.append(node)

    def run(self, input_data: Any) -> Any:
        # Very small stub: pass input through nodes sequentially
        data = input_data
        for n in self.nodes:
            try:
                data = n.process(data)
            except AttributeError:
                # node has no process method, skip
                pass
        return data
