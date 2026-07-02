from utils import mean, is_palindrome, dedupe_preserve_order


def test_mean():
    assert mean([1, 2, 3, 4]) == 2.5


def test_mean_single_value():
    assert mean([5]) == 5


def test_is_palindrome_ignores_case_and_spaces():
    assert is_palindrome("Never Odd Or Even") is True


def test_is_palindrome_false_case():
    assert is_palindrome("hello") is False


def test_dedupe_preserve_order():
    assert dedupe_preserve_order([3, 1, 2, 1, 3, 4]) == [3, 1, 2, 4]
