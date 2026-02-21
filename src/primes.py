"""
Prime Numbers Module

Provides an efficient implementation for finding prime numbers
using the Sieve of Eratosthenes algorithm.
"""

from typing import List


def find_primes(n: int) -> List[int]:
    """Find all prime numbers less than n using Sieve of Eratosthenes.

    The Sieve of Eratosthenes is an ancient algorithm for finding all prime
    numbers up to a specified integer. It works by iteratively marking the
    multiples of each prime number as composite (not prime).

    Time Complexity: O(n log log n)
    Space Complexity: O(n)

    Args:
        n: The upper bound (exclusive) for finding primes. Must be >= 2.

    Returns:
        A list of all prime numbers less than n, sorted in ascending order.

    Raises:
        ValueError: If n is less than 2.

    Examples:
        >>> find_primes(10)
        [2, 3, 5, 7]
        >>> find_primes(20)
        [2, 3, 5, 7, 11, 13, 17, 19]
        >>> find_primes(2)
        []
    """
    if n < 2:
        raise ValueError("n must be at least 2")

    if n == 2:
        return []

    # Initialize sieve: True means the number is potentially prime
    is_prime = [True] * n
    is_prime[0] = is_prime[1] = False

    # Only need to check up to sqrt(n)
    sqrt_n = int(n ** 0.5) + 1

    for i in range(2, sqrt_n):
        if is_prime[i]:
            # Mark all multiples of i as not prime
            # Start from i*i because smaller multiples are already marked
            for j in range(i * i, n, i):
                is_prime[j] = False

    # Collect all prime numbers
    return [i for i in range(2, n) if is_prime[i]]


def is_prime(num: int) -> bool:
    """Check if a single number is prime.

    Args:
        num: The number to check.

    Returns:
        True if the number is prime, False otherwise.
    """
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False

    for i in range(3, int(num ** 0.5) + 1, 2):
        if num % i == 0:
            return False
    return True


def count_primes(n: int) -> int:
    """Count the number of primes less than n.

    Args:
        n: The upper bound (exclusive).

    Returns:
        The count of prime numbers less than n.
    """
    return len(find_primes(n))


if __name__ == "__main__":
    # Demo the prime finder
    import sys

    if len(sys.argv) > 1:
        try:
            limit = int(sys.argv[1])
            primes = find_primes(limit)
            print(f"Found {len(primes)} primes less than {limit}:")
            print(primes)
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
    else:
        # Default demo
        print("Prime Numbers Finder")
        print("=" * 40)
        for limit in [10, 50, 100]:
            primes = find_primes(limit)
            print(f"Primes less than {limit}: {primes}")
            print(f"Count: {len(primes)}")
            print()