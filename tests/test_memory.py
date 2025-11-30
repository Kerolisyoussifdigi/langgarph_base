from src.langgraph_project.memory.conversation_memory import ConversationMemory


def test_conversation_memory():
    m = ConversationMemory()
    m.add_turn("u", "a")
    assert len(m.get_recent(1)) == 1
