"""
Longest Substring Module

Provides an efficient implementation for finding the length of the longest
substring without repeating characters using the sliding window technique.
"""

from typing import Dict


def longest_substring(s: str) -> int:
    """Find the length of the longest substring without repeating characters.

    Uses the sliding window technique with a hash map for O(n) time complexity.
    The window slides to maintain a substring with all unique characters.

    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(min(n, m)) where m is the character set size

    Args:
        s: The input string to analyze.

    Returns:
        The length of the longest substring without repeating characters.

    Examples:
        >>> longest_substring("abcabcbb")
        3
        >>> longest_substring("bbbbb")
        1
        >>> longest_substring("pwwkew")
        3
        >>> longest_substring("")
        0
    """
    if not s:
        return 0

    # Dictionary to store the most recent index of each character
    char_index: Dict[str, int] = {}

    max_length = 0
    window_start = 0

    for i, char in enumerate(s):
        # If character is in the current window, move window start
        if char in char_index and char_index[char] >= window_start:
            window_start = char_index[char] + 1

        # Update the character's index
        char_index[char] = i

        # Update max length
        current_length = i - window_start + 1
        max_length = max(max_length, current_length)

    return max_length


def longest_substring_with_result(s: str) -> tuple[int, str]:
    """Find the length and one instance of the longest substring without repeating characters.

    Args:
        s: The input string to analyze.

    Returns:
        A tuple of (length, substring) where substring is one example of the
        longest substring without repeating characters.

    Examples:
        >>> longest_substring_with_result("abcabcbb")
        (3, 'abc')
    """
    if not s:
        return (0, "")

    char_index: Dict[str, int] = {}
    max_length = 0
    max_start = 0
    window_start = 0

    for i, char in enumerate(s):
        if char in char_index and char_index[char] >= window_start:
            window_start = char_index[char] + 1

        char_index[char] = i

        current_length = i - window_start + 1
        if current_length > max_length:
            max_length = current_length
            max_start = window_start

    return (max_length, s[max_start:max_start + max_length])


def count_unique_substrings(s: str) -> int:
    """Count all unique substrings in a string.

    This is a utility function that finds all unique substrings.

    Args:
        s: The input string.

    Returns:
        The count of unique substrings.
    """
    unique_substrings = set()
    n = len(s)

    for i in range(n):
        for j in range(i + 1, n + 1):
            unique_substrings.add(s[i:j])

    return len(unique_substrings)


if __name__ == "__main__":
    # Demo the longest substring finder
    import sys

    print("Longest Substring Without Repeating Characters")
    print("=" * 50)

    test_cases = [
        "abcabcbb",
        "bbbbb",
        "pwwkew",
        "",
        " ",
        "au",
        "dvdf",
        "anviaj",
    ]

    if len(sys.argv) > 1:
        test_cases = sys.argv[1:]

    for test in test_cases:
        length, substring = longest_substring_with_result(test)
        print(f"Input: '{test}'")
        print(f"Length: {length}")
        print(f"Substring: '{substring}'")
        print("-" * 30)