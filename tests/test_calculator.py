"""Unit tests for the Calculator module."""

import pytest
from src.calculator import Calculator, perform_operation


class TestCalculator:
    """Test cases for the Calculator class."""

    def setup_method(self):
        """Set up test fixtures."""
        self.calc = Calculator()

    # Addition tests
    def test_add_positive_numbers(self):
        assert self.calc.add(5, 3) == 8

    def test_add_negative_numbers(self):
        assert self.calc.add(-5, -3) == -8

    def test_add_mixed_numbers(self):
        assert self.calc.add(-5, 3) == -2

    def test_add_zero(self):
        assert self.calc.add(5, 0) == 5

    def test_add_floats(self):
        assert self.calc.add(2.5, 3.5) == 6.0

    # Subtraction tests
    def test_subtract_positive_numbers(self):
        assert self.calc.subtract(5, 3) == 2

    def test_subtract_negative_numbers(self):
        assert self.calc.subtract(-5, -3) == -2

    def test_subtract_mixed_numbers(self):
        assert self.calc.subtract(-5, 3) == -8

    def test_subtract_zero(self):
        assert self.calc.subtract(5, 0) == 5

    def test_subtract_floats(self):
        assert self.calc.subtract(5.5, 2.5) == 3.0

    # Multiplication tests
    def test_multiply_positive_numbers(self):
        assert self.calc.multiply(5, 3) == 15

    def test_multiply_negative_numbers(self):
        assert self.calc.multiply(-5, -3) == 15

    def test_multiply_mixed_numbers(self):
        assert self.calc.multiply(-5, 3) == -15

    def test_multiply_by_zero(self):
        assert self.calc.multiply(5, 0) == 0

    def test_multiply_floats(self):
        assert self.calc.multiply(2.5, 4) == 10.0

    # Division tests
    def test_divide_positive_numbers(self):
        assert self.calc.divide(6, 3) == 2

    def test_divide_negative_numbers(self):
        assert self.calc.divide(-6, -3) == 2

    def test_divide_mixed_numbers(self):
        assert self.calc.divide(-6, 3) == -2

    def test_divide_floats(self):
        assert self.calc.divide(7.5, 2.5) == 3.0

    def test_divide_by_zero_raises_error(self):
        with pytest.raises(ZeroDivisionError):
            self.calc.divide(5, 0)

    def test_divide_zero_by_number(self):
        assert self.calc.divide(0, 5) == 0

    def test_divide_non_integer_result(self):
        result = self.calc.divide(5, 2)
        assert result == 2.5


class TestPerformOperation:
    """Test cases for the perform_operation function."""

    def setup_method(self):
        """Set up test fixtures."""
        self.calc = Calculator()

    def test_perform_addition(self):
        assert perform_operation(self.calc, '+', 5, 3) == 8

    def test_perform_subtraction(self):
        assert perform_operation(self.calc, '-', 5, 3) == 2

    def test_perform_multiplication(self):
        assert perform_operation(self.calc, '*', 5, 3) == 15

    def test_perform_division(self):
        assert perform_operation(self.calc, '/', 6, 3) == 2

    def test_perform_division_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            perform_operation(self.calc, '/', 5, 0)