"""Calculator tool stub"""
from __future__ import annotations


class CalculatorTool:
    def calculate(self, expr: str) -> str:
        # Do not eval untrusted input in real code — this is a stub.
        try:
            return str(eval(expr, {}, {}))
        except Exception:
            return "error"
