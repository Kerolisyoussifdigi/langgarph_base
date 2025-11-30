"""Tool node stub to call external tools"""
from __future__ import annotations


class ToolNode:
    def __init__(self, tool_name: str = "custom") -> None:
        self.tool_name = tool_name

    def process(self, input_data: str) -> str:
        return f"[Tool:{self.tool_name}] processed {input_data}"
