from src.langgraph_project.graphs.agent_graph import AgentGraph


def test_agent_graph_runs():
    g = AgentGraph()
    out = g.run("ping")
    assert isinstance(out, str)
