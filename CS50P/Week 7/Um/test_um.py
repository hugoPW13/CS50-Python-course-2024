from um import count

def test_basic_um():
    assert count("um") == 1

def test_um_with_punctuation():
    assert count("um?") == 1
    assert count("um!") == 1
    assert count("um...") == 1

def test_case_insensitivity():
    assert count("Um") == 1
    assert count("UM") == 1
    assert count("uM") == 1

def test_multiple_um():
    assert count("Um, thanks, um...") == 2
    assert count("um, um") == 2

def test_non_um_word():
    assert count("yummy") == 0
    assert count("aluminum") == 0

def test_empty_string():
    assert count("") == 0
