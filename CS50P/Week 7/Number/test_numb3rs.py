import pytest
from numb3rs import validate

# Test cases
def test_valid_ip():
    assert validate("127.0.0.1") == True
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True
    assert validate("192.168.1.1") == True
    assert validate("10.0.0.1") == True

def test_invalid_ip():
    assert validate("512.512.512.512") == False  # Out of range
    assert validate("1.2.3.1000") == False  # Out of range
    assert validate("1.2.3") == False  # Missing octets
    assert validate("1.2.3.") == False  # Trailing dot
    assert validate("a.b.c.d") == False  # Non-numeric
    assert validate("256.256.256.256") == False  # Out of range
    assert validate("192.168.-1.1") == False  # Negative number
    assert validate("123.456.789.0") == False  # Out of range
    assert validate("abc.def.ghi.jkl") == False  # Non-numeric
    assert validate("10.10.10.10/24") == False  # Invalid format (CIDR notation)
