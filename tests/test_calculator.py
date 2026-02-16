"""Comprehensive pytest tests for Calculator class."""

import pytest
from calculator import Calculator


class TestAdd:
    """Test cases for the add method."""

    @pytest.mark.parametrize("a,b,expected", [
        (5, 3, 8.0),
        (10, 20, 30.0),
        (-5, 3, -2.0),
        (-5, -3, -8.0),
        (0, 0, 0.0),
        (0, 5, 5.0),
        (5, 0, 5.0),
        (2.5, 3.5, 6.0),
        (1.1, 2.2, 3.3),
        (-2.5, 1.5, -1.0),
    ])
    def test_add_various_inputs(self, a, b, expected):
        """Test addition with positive, negative, zero, and float values."""
        calc = Calculator()
        result = calc.add(a, b)
        assert result == pytest.approx(expected)
        assert result in calc.history


class TestSubtract:
    """Test cases for the subtract method."""

    @pytest.mark.parametrize("a,b,expected", [
        (10, 3, 7.0),
        (5, 10, -5.0),
        (-5, 3, -8.0),
        (-5, -3, -2.0),
        (0, 0, 0.0),
        (0, 5, -5.0),
        (5, 0, 5.0),
        (5.5, 2.5, 3.0),
        (2.2, 1.1, 1.1),
        (-3.5, 1.5, -5.0),
    ])
    def test_subtract_various_inputs(self, a, b, expected):
        """Test subtraction with positive, negative, zero, and float values."""
        calc = Calculator()
        result = calc.subtract(a, b)
        assert result == pytest.approx(expected)
        assert result in calc.history


class TestMultiply:
    """Test cases for the multiply method."""

    @pytest.mark.parametrize("a,b,expected", [
        (5, 3, 15.0),
        (10, 2, 20.0),
        (-5, 3, -15.0),
        (-5, -3, 15.0),
        (0, 5, 0.0),
        (5, 0, 0.0),
        (0, 0, 0.0),
        (2.5, 2, 5.0),
        (1.5, 2.0, 3.0),
        (-2.5, 2.0, -5.0),
    ])
    def test_multiply_various_inputs(self, a, b, expected):
        """Test multiplication with positive, negative, zero, and float values."""
        calc = Calculator()
        result = calc.multiply(a, b)
        assert result == pytest.approx(expected)
        assert result in calc.history


class TestDivide:
    """Test cases for the divide method."""

    @pytest.mark.parametrize("a,b,expected", [
        (10, 2, 5.0),
        (15, 3, 5.0),
        (-10, 2, -5.0),
        (-10, -2, 5.0),
        (0, 5, 0.0),
        (5.0, 2.0, 2.5),
        (7.5, 2.5, 3.0),
        (-7.5, 2.5, -3.0),
    ])
    def test_divide_various_inputs(self, a, b, expected):
        """Test division with positive, negative, and float values."""
        calc = Calculator()
        result = calc.divide(a, b)
        assert result == pytest.approx(expected)
        assert result in calc.history

    def test_divide_by_zero(self):
        """Test that division by zero raises ZeroDivisionError."""
        calc = Calculator()
        with pytest.raises(ZeroDivisionError):
            calc.divide(10, 0)


class TestPower:
    """Test cases for the power method."""

    @pytest.mark.parametrize("a,b,expected", [
        (2, 3, 8.0),
        (5, 2, 25.0),
        (10, 1, 10.0),
        (3, 0, 1.0),
        (0, 5, 0.0),
        (2, -2, 0.25),
        (-2, 3, -8.0),
        (-2, 2, 4.0),
        (2.5, 2, 6.25),
        (4, 0.5, 2.0),
    ])
    def test_power_various_inputs(self, a, b, expected):
        """Test power with positive, negative, zero exponent, and float values."""
        calc = Calculator()
        result = calc.power(a, b)
        assert result == pytest.approx(expected)
        assert result in calc.history


class TestSqrt:
    """Test cases for the sqrt method."""

    @pytest.mark.parametrize("a,expected", [
        (4, 2.0),
        (9, 3.0),
        (16, 4.0),
        (0, 0.0),
        (2.25, 1.5),
        (6.25, 2.5),
    ])
    def test_sqrt_positive_and_zero(self, a, expected):
        """Test square root with positive and zero values."""
        calc = Calculator()
        result = calc.sqrt(a)
        assert result == pytest.approx(expected)
        assert result in calc.history

    def test_sqrt_negative(self):
        """Test that square root of negative number raises ValueError."""
        calc = Calculator()
        with pytest.raises(ValueError):
            calc.sqrt(-4)


class TestMemory:
    """Test cases for memory operations."""

    def test_memory_store_and_recall(self):
        """Test storing and recalling values from memory."""
        calc = Calculator()
        calc.memory_store(42)
        assert calc.memory_recall() == 42.0

    def test_memory_store_float(self):
        """Test storing float values in memory."""
        calc = Calculator()
        calc.memory_store(3.14159)
        assert calc.memory_recall() == pytest.approx(3.14159)

    def test_memory_clear(self):
        """Test clearing memory resets to zero."""
        calc = Calculator()
        calc.memory_store(100)
        calc.memory_clear()
        assert calc.memory_recall() == 0.0

    def test_memory_initial_value(self):
        """Test that memory is initialized to zero."""
        calc = Calculator()
        assert calc.memory_recall() == 0.0

    def test_memory_overwrite(self):
        """Test that storing a new value overwrites the old one."""
        calc = Calculator()
        calc.memory_store(10)
        calc.memory_store(20)
        assert calc.memory_recall() == 20.0


class TestHistory:
    """Test cases for history tracking."""

    def test_history_empty_on_init(self):
        """Test that history is empty when calculator is initialized."""
        calc = Calculator()
        assert calc.history == []

    def test_history_tracks_add(self):
        """Test that history tracks addition operations."""
        calc = Calculator()
        calc.add(5, 3)
        assert len(calc.history) == 1
        assert calc.history[0] == 8.0

    def test_history_tracks_subtract(self):
        """Test that history tracks subtraction operations."""
        calc = Calculator()
        calc.subtract(10, 3)
        assert len(calc.history) == 1
        assert calc.history[0] == 7.0

    def test_history_tracks_multiply(self):
        """Test that history tracks multiplication operations."""
        calc = Calculator()
        calc.multiply(5, 3)
        assert len(calc.history) == 1
        assert calc.history[0] == 15.0

    def test_history_tracks_divide(self):
        """Test that history tracks division operations."""
        calc = Calculator()
        calc.divide(10, 2)
        assert len(calc.history) == 1
        assert calc.history[0] == 5.0

    def test_history_tracks_power(self):
        """Test that history tracks power operations."""
        calc = Calculator()
        calc.power(2, 3)
        assert len(calc.history) == 1
        assert calc.history[0] == 8.0

    def test_history_tracks_sqrt(self):
        """Test that history tracks square root operations."""
        calc = Calculator()
        calc.sqrt(9)
        assert len(calc.history) == 1
        assert calc.history[0] == 3.0

    def test_history_tracks_multiple_operations(self):
        """Test that history tracks multiple operations in sequence."""
        calc = Calculator()
        calc.add(5, 3)
        calc.subtract(10, 2)
        calc.multiply(4, 5)
        calc.divide(20, 4)
        assert len(calc.history) == 4
        assert calc.history == [8.0, 8.0, 20.0, 5.0]

    def test_history_does_not_track_memory_operations(self):
        """Test that memory operations don't affect history."""
        calc = Calculator()
        calc.memory_store(42)
        calc.memory_recall()
        calc.memory_clear()
        assert calc.history == []
