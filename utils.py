"""Small utility library used as a demo target for auto-fix-agent."""


def mean(nums):
    """Return the arithmetic mean of a list of numbers."""
    return sum(nums) / len(nums)


def is_palindrome(s):
    """Return True if s reads the same forwards and backwards, ignoring case and spaces."""
    normalized = s.replace(" ", "").lower()
    return normalized == normalized[::-1]


def dedupe_preserve_order(items):
    """Return items with duplicates removed, preserving first-seen order."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
