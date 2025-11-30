from src.langgraph_project.nodes.llm_node import LLMNode


def test_llm_node_process():
    n = LLMNode(model="test")
    out = n.process("hello")
    assert "LLM:test" in out
