from langchain_core.tools import tool


@tool
def find_sum(x: int, y: int) -> int:
    """Sum function"""
    return x + y


@tool
def find_product(x: int, y: int) -> int:
    """Product function"""
    return x * y


@tool
def find_divide(x: int, y: int) -> float:
    """Divide function"""
    return x / y


@tool
def find_subtract(x: int, y: int) -> int:
    """Subtract function"""
    return x - y
