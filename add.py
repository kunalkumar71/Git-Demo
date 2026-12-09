def add(a: int | float, b: int | float) -> int | float:
    """Return the sum of two integers or floating-point numbers."""
    if isinstance(a, bool) or not isinstance(a, (int, float)):
        raise TypeError("a must be an int or float")
    if isinstance(b, bool) or not isinstance(b, (int, float)):
        raise TypeError("b must be an int or float")

    return a + b
