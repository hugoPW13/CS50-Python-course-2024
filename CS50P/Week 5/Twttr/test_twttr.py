import pytest
from twttr import shorten

def test_shorten():
    assert shorten("hello") == "hll"
    assert shorten("world") == "wrld"
    assert shorten("twttr") == "twttr"
    assert shorten("python") == "pythn"
    assert shorten("AEIOU") == ""
    assert shorten("abcdefghijklmnopqrstuvwxyz") == "bcdfghjklmnpqrstvwxyz"
    assert shorten("") == ""
    assert shorten("!?.,") == ("!?.,")
    assert shorten("1234") == ("1234")

if __name__ == "__main__":
    pytest.main()
