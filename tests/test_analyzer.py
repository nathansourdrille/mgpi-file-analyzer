import pytest
from file_analyzer.file_analyzer import count_lines, count_words, count_char, to_upper

@pytest.mark.parametrize("content, expected", [
    ("Hello\nWorld\nPython", 3),
    ("OneLine", 1),
    ("", 0),
    ("\n\n", 2),
    ("Line1\nLine2\n", 2)
])
def test_count_lines(content, expected):
    assert count_lines(content) == expected

@pytest.mark.parametrize("content, expected", [
    ("Hello World Python", 3),
    ("  Hello   World  ", 2),
    ("One\tTwo\nThree", 3),
    ("", 0),
    ("Word", 1)
])
def test_count_words(content, expected):
    assert count_words(content) == expected

@pytest.mark.parametrize("content, char, expected", [
    ("banana", "a", 3),
    ("banana", "z", 0),
    ("Banana", "b", 0),
    ("", "a", 0),
    ("...!!!", "!", 3)
])
def test_count_char(content, char, expected):
    assert count_char(content, char) == expected

@pytest.mark.parametrize("content, expected", [
    ("hello", "HELLO"),
    ("HeLLo", "HELLO"),
    ("123!", "123!"),
    ("", "")
])
def test_to_upper(content, expected):
    assert to_upper(content) == expected

