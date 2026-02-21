"""Unit tests for the Primes module."""

import pytest
from src.primes import find_primes, is_prime, count_primes


class TestFindPrimes:
    """Test cases for the find_primes function."""

    def test_find_primes_basic(self):
        """Test finding primes less than 10."""
        assert find_primes(10) == [2, 3, 5, 7]

    def test_find_primes_20(self):
        """Test finding primes less than 20."""
        assert find_primes(20) == [2, 3, 5, 7, 11, 13, 17, 19]

    def test_find_primes_small_limit(self):
        """Test with limit of 2 (no primes less than 2)."""
        assert find_primes(2) == []

    def test_find_primes_3(self):
        """Test with limit of 3."""
        assert find_primes(3) == [2]

    def test_find_primes_5(self):
        """Test with limit of 5."""
        assert find_primes(5) == [2, 3]

    def test_find_primes_100(self):
        """Test finding primes less than 100."""
        primes = find_primes(100)
        expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
        assert primes == expected

    def test_find_primes_invalid_input_zero(self):
        """Test with invalid input (0)."""
        with pytest.raises(ValueError, match="n must be at least 2"):
            find_primes(0)

    def test_find_primes_invalid_input_negative(self):
        """Test with invalid input (negative number)."""
        with pytest.raises(ValueError, match="n must be at least 2"):
            find_primes(-10)

    def test_find_primes_invalid_input_one(self):
        """Test with invalid input (1)."""
        with pytest.raises(ValueError, match="n must be at least 2"):
            find_primes(1)

    def test_find_primes_large_number(self):
        """Test with a larger number for performance verification."""
        primes = find_primes(1000)
        assert len(primes) == 168  # There are 168 primes less than 1000
        assert primes[0] == 2
        assert primes[-1] == 997


class TestIsPrime:
    """Test cases for the is_prime function."""

    def test_is_prime_for_small_primes(self):
        """Test small prime numbers."""
        for p in [2, 3, 5, 7, 11, 13]:
            assert is_prime(p) is True

    def test_is_prime_for_composites(self):
        """Test composite numbers."""
        for n in [4, 6, 8, 9, 10, 12, 15, 20]:
            assert is_prime(n) is False

    def test_is_prime_for_zero_and_one(self):
        """Test edge cases 0 and 1."""
        assert is_prime(0) is False
        assert is_prime(1) is False

    def test_is_prime_for_negative_numbers(self):
        """Test negative numbers."""
        assert is_prime(-1) is False
        assert is_prime(-7) is False

    def test_is_prime_for_larger_primes(self):
        """Test larger prime numbers."""
        for p in [97, 101, 103, 997]:
            assert is_prime(p) is True

    def test_is_prime_even_numbers(self):
        """Test that even numbers > 2 are not prime."""
        for n in [4, 6, 8, 100, 1000]:
            assert is_prime(n) is False


class TestCountPrimes:
    """Test cases for the count_primes function."""

    def test_count_primes_10(self):
        """Test counting primes less than 10."""
        assert count_primes(10) == 4

    def test_count_primes_100(self):
        """Test counting primes less than 100."""
        assert count_primes(100) == 25

    def test_count_primes_1000(self):
        """Test counting primes less than 1000."""
        assert count_primes(1000) == 168

    def test_count_primes_small(self):
        """Test counting primes with small limits."""
        assert count_primes(2) == 0
        assert count_primes(3) == 1
        assert count_primes(5) == 2