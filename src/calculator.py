"""
Simple Calculator Module

A command-line calculator that supports basic arithmetic operations
with comprehensive error handling.
"""


class Calculator:
    """A simple calculator class supporting basic arithmetic operations."""

    @staticmethod
    def add(a: float, b: float) -> float:
        """Return the sum of two numbers."""
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        """Return the difference of two numbers."""
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        """Return the product of two numbers."""
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        """Return the quotient of two numbers.

        Raises:
            ZeroDivisionError: If divisor is zero.
        """
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b


def get_number(prompt: str) -> float:
    """Get a valid number from user input.

    Args:
        prompt: The prompt to display to the user.

    Returns:
        The validated number entered by the user.

    Raises:
        ValueError: If input cannot be converted to a number.
    """
    while True:
        try:
            value = input(prompt)
            return float(value)
        except ValueError:
            print(f"Invalid input '{value}'. Please enter a valid number.")


def get_operation() -> str:
    """Get a valid operation from user input.

    Returns:
        The validated operation character (+, -, *, /).
    """
    valid_operations = {'+', '-', '*', '/'}

    while True:
        operation = input("Enter operation (+, -, *, /): ").strip()
        if operation in valid_operations:
            return operation
        print(f"Invalid operation '{operation}'. Please enter +, -, *, or /.")


def perform_operation(calc: Calculator, operation: str, a: float, b: float) -> float:
    """Perform the specified operation on two numbers.

    Args:
        calc: The calculator instance.
        operation: The operation to perform.
        a: The first operand.
        b: The second operand.

    Returns:
        The result of the operation.
    """
    operations = {
        '+': calc.add,
        '-': calc.subtract,
        '*': calc.multiply,
        '/': calc.divide,
    }
    return operations[operation](a, b)


def main() -> None:
    """Run the interactive calculator."""
    calc = Calculator()

    print("=" * 40)
    print("       SIMPLE CALCULATOR")
    print("=" * 40)
    print("Supported operations: +, -, *, /")
    print("Enter 'q' at any time to quit")
    print("=" * 40)

    while True:
        try:
            # Get first number
            first_input = input("\nEnter first number (or 'q' to quit): ").strip()
            if first_input.lower() == 'q':
                print("Thank you for using the calculator. Goodbye!")
                break

            try:
                a = float(first_input)
            except ValueError:
                print(f"Invalid input '{first_input}'. Please enter a valid number.")
                continue

            # Get operation
            operation = get_operation()

            # Get second number
            b = get_number("Enter second number: ")

            # Perform calculation
            result = perform_operation(calc, operation, a, b)

            # Display result
            print(f"\nResult: {a} {operation} {b} = {result}")

        except ZeroDivisionError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\n\nCalculator interrupted. Goodbye!")
            break


if __name__ == "__main__":
    main()