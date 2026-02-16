"""Calculator module with memory and history features."""

import math


class Calculator:
    """A calculator class with basic operations, memory, and history tracking."""

    def __init__(self):
        """Initialize calculator with memory set to 0 and empty history."""
        self.memory = 0
        self.history = []

    def add(self, a, b):
        """
        Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            float: Sum of a and b
        """
        result = float(a + b)
        self.history.append(result)
        return result

    def subtract(self, a, b):
        """
        Subtract b from a.

        Args:
            a: First number
            b: Second number

        Returns:
            float: Difference of a and b
        """
        result = float(a - b)
        self.history.append(result)
        return result

    def multiply(self, a, b):
        """
        Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            float: Product of a and b
        """
        result = float(a * b)
        self.history.append(result)
        return result

    def divide(self, a, b):
        """
        Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            float: Quotient of a and b

        Raises:
            ZeroDivisionError: If b is 0
        """
        if b == 0:
            raise ZeroDivisionError("division by zero")
        result = float(a / b)
        self.history.append(result)
        return result

    def power(self, a, b):
        """
        Raise a to the power of b.

        Args:
            a: Base number
            b: Exponent

        Returns:
            float: a raised to the power of b
        """
        result = float(a ** b)
        self.history.append(result)
        return result

    def sqrt(self, a):
        """
        Calculate the square root of a.

        Args:
            a: Number to calculate square root of

        Returns:
            float: Square root of a

        Raises:
            ValueError: If a is negative
        """
        if a < 0:
            raise ValueError("math domain error")
        result = float(math.sqrt(a))
        self.history.append(result)
        return result

    def memory_store(self, value):
        """
        Store a value in memory.

        Args:
            value: Value to store in memory
        """
        self.memory = value

    def memory_recall(self):
        """
        Recall the value stored in memory.

        Returns:
            float: The value stored in memory
        """
        return float(self.memory)

    def memory_clear(self):
        """Clear the memory by resetting it to 0."""
        self.memory = 0
