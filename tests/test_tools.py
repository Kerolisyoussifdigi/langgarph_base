from src.langgraph_project.tools.calculator_tool import CalculatorTool


def test_calculator_tool():
    c = CalculatorTool()
    assert c.calculate("1+1") == "2"
