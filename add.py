class Calculator:
    """Provide basic arithmetic operations."""

    @staticmethod
    def add(a: int | float, b: int | float) -> int | float:
        """Return the sum of two integers or floating-point numbers."""
        if isinstance(a, bool) or not isinstance(a, (int, float)):
            raise TypeError("a must be an int or float")
        if isinstance(b, bool) or not isinstance(b, (int, float)):
            raise TypeError("b must be an int or float")

        return a + b

    @staticmethod
    def subtract(a: int | float, b: int | float) -> int | float:
        """Return the difference between two integers or floating-point numbers."""
        if isinstance(a, bool) or not isinstance(a, (int, float)):
            raise TypeError("a must be an int or float")
        if isinstance(b, bool) or not isinstance(b, (int, float)):
            raise TypeError("b must be an int or float")

        return a - b

    @staticmethod
    def multiply(a: int | float, b: int | float) -> int | float:
        """Return the product of two integers or floating-point numbers."""
        if isinstance(a, bool) or not isinstance(a, (int, float)):
            raise TypeError("a must be an int or float")
        if isinstance(b, bool) or not isinstance(b, (int, float)):
            raise TypeError("b must be an int or float")

        return a * b

    @staticmethod
    def divide(a: int | float, b: int | float) -> float:
        """Return the quotient of two integers or floating-point numbers."""
        if isinstance(a, bool) or not isinstance(a, (int, float)):
            raise TypeError("a must be an int or float")
        if isinstance(b, bool) or not isinstance(b, (int, float)):
            raise TypeError("b must be an int or float")
        if b == 0:
            raise ZeroDivisionError("b must not be zero")

        return a / b


add = Calculator.add
subtract = Calculator.subtract
multiply = Calculator.multiply
divide = Calculator.divide
