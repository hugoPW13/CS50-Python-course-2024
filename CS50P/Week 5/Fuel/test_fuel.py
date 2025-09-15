import pytest
from fuel import convert, gauge

# Test cases for the convert function
def test_convert_valid():
    assert convert("1/2") == 50
    assert convert("3/4") == 75
    assert convert("5/5") == 100
    assert convert("0/5") == 0

def test_convert_invalid_fraction():
    with pytest.raises(ValueError):
        convert("6/4")  # Numerator cannot be greater than denominator

    with pytest.raises(ValueError):
        convert("abc/4")  # Invalid input, not a number

def test_convert_zero_denominator():
    with pytest.raises(ZeroDivisionError):
        convert("3/0")

# Test cases for the gauge function
def test_gauge():
    assert gauge(0) == "E"  # Percentage is less than or equal to 1
    assert gauge(1) == "E"  # Percentage is 1
    assert gauge(99) == "F"  # Percentage is 99
    assert gauge(100) == "F"  # Percentage is greater than or equal to 99
    assert gauge(50) == "50%"  # Normal case in between

if __name__ == "__main__":
    pytest.main()
