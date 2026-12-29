
from langchain_core.tools import tool

@tool
def multiply_num(a: float, b: float) -> float:
    """
    Multiply two numbers together.

    Args:
        a: First number.
        b: Second number.

    Returns:
        Product of the two numbers.
    """
    return a * b
