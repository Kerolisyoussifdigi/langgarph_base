"""Entry point for demo runs"""
from __future__ import annotations

from src.langgraph_project.graphs.agent_graph import AgentGraph


def main() -> None:
    print("Starting LangGraph demo...")
    g = AgentGraph()
    out = g.run("Hello from demo")
    print("Graph output:", out)


if __name__ == "__main__":
    main()
