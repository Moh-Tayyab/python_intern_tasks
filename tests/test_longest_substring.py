"""Unit tests for the Longest Substring module."""

import pytest
from src.longest_substring import (
    longest_substring,
    longest_substring_with_result,
    count_unique_substrings,
)


class TestLongestSubstring:
    """Test cases for the longest_substring function."""

    def test_example_1(self):
        """Test with 'abcabcbb' - expected result: 3."""
        assert longest_substring("abcabcbb") == 3

    def test_example_2(self):
        """Test with 'bbbbb' - expected result: 1."""
        assert longest_substring("bbbbb") == 1

    def test_example_3(self):
        """Test with 'pwwkew' - expected result: 3."""
        assert longest_substring("pwwkew") == 3

    def test_empty_string(self):
        """Test with empty string."""
        assert longest_substring("") == 0

    def test_single_character(self):
        """Test with single character."""
        assert longest_substring("a") == 1

    def test_single_space(self):
        """Test with single space."""
        assert longest_substring(" ") == 1

    def test_two_different_characters(self):
        """Test with two different characters."""
        assert longest_substring("ab") == 2

    def test_two_same_characters(self):
        """Test with two same characters."""
        assert longest_substring("aa") == 1

    def test_all_unique(self):
        """Test with all unique characters."""
        assert longest_substring("abcdefg") == 7

    def test_all_same(self):
        """Test with all same characters."""
        assert longest_substring("aaaaaa") == 1

    def test_complex_case_1(self):
        """Test with 'dvdf' - expected result: 3."""
        assert longest_substring("dvdf") == 3

    def test_complex_case_2(self):
        """Test with 'anviaj' - expected result: 5."""
        assert longest_substring("anviaj") == 5

    def test_with_numbers(self):
        """Test with numeric characters."""
        assert longest_substring("1231234") == 4

    def test_with_special_chars(self):
        """Test with special characters."""
        assert longest_substring("!@#$%^&*()") == 10

    def test_mixed_chars(self):
        """Test with mixed character types."""
        assert longest_substring("a1b2c3a1") == 6

    def test_repeating_pattern(self):
        """Test with repeating pattern."""
        assert longest_substring("ababab") == 2

    def test_longer_unique_sequence(self):
        """Test finding longer sequence after shorter one."""
        assert longest_substring("aab") == 2

    def test_unicode_characters(self):
        """Test with unicode characters."""
        assert longest_substring("日本語日本") == 3

    def test_unicode_emoji(self):
        """Test with emoji characters."""
        assert longest_substring("😀😃😄😁😆") == 5


class TestLongestSubstringWithResult:
    """Test cases for the longest_substring_with_result function."""

    def test_example_1_with_result(self):
        """Test with 'abcabcbb' - should return (3, 'abc')."""
        length, substring = longest_substring_with_result("abcabcbb")
        assert length == 3
        assert substring == "abc"

    def test_example_2_with_result(self):
        """Test with 'bbbbb' - should return (1, 'b')."""
        length, substring = longest_substring_with_result("bbbbb")
        assert length == 1
        assert substring == "b"

    def test_empty_string_with_result(self):
        """Test empty string."""
        assert longest_substring_with_result("") == (0, "")

    def test_all_unique_with_result(self):
        """Test with all unique characters."""
        length, substring = longest_substring_with_result("abcdef")
        assert length == 6
        assert substring == "abcdef"


class TestCountUniqueSubstrings:
    """Test cases for the count_unique_substrings function."""

    def test_empty_string(self):
        """Test empty string."""
        assert count_unique_substrings("") == 0

    def test_single_char(self):
        """Test single character."""
        assert count_unique_substrings("a") == 1

    def test_two_same_chars(self):
        """Test two same characters."""
        # Substrings: 'a', 'a', 'aa' -> unique: 'a', 'aa' = 2
        assert count_unique_substrings("aa") == 2

    def test_two_different_chars(self):
        """Test two different characters."""
        # Substrings: 'a', 'b', 'ab' = 3
        assert count_unique_substrings("ab") == 3

    def test_three_unique_chars(self):
        """Test three unique characters."""
        # Substrings: a, b, c, ab, bc, abc = 6
        assert count_unique_substrings("abc") == 6