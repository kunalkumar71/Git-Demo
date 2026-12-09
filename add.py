from collections.abc import Callable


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


def _read_number(prompt: str) -> int | float:
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            try:
                return float(value)
            except ValueError:
                print("Please enter a valid number.")


def main() -> None:
    operations: dict[
        str, tuple[str, Callable[[int | float, int | float], int | float]]
    ] = {
        "1": ("Addition", Calculator.add),
        "2": ("Subtraction", Calculator.subtract),
        "3": ("Multiplication", Calculator.multiply),
        "4": ("Division", Calculator.divide),
    }

    print("Select an operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    choice = input("Enter your choice (1-4): ").strip()

    selected_operation = operations.get(choice)
    if selected_operation is None:
        print("Invalid choice. Please run the program again and select 1-4.")
        return

    operation_name, operation = selected_operation
    first_number = _read_number("Enter the first number: ")
    second_number = _read_number("Enter the second number: ")

    try:
        result = operation(first_number, second_number)
    except ZeroDivisionError:
        print("Error: cannot divide by zero.")
        return

    print(f"{operation_name} result: {result}")


if __name__ == "__main__":
    main()
