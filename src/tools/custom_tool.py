"""Custom tool for user extensions"""
from __future__ import annotations


class CustomTool:
    def run(self, data: str) -> str:
        return f"custom:{data}"
