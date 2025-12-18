import pytest
import os
from file_analyzer.file_analyzer import count_lines, count_words

def test_basic_analysis():
    test_file = "test_ci.txt"
    with open(test_file, "w") as f:
        f.write("Ligne 1\nLigne 2\nLigne 3")
    
    assert count_lines(test_file) == 3
    assert count_words(test_file) == 6
    
    os.remove(test_file)
