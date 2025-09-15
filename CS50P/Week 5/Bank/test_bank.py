import pytest
from bank import value

def test_para_hola():
    assert value("hello") == 0

def test_para_h():
    assert value("h") == 20
    assert value("Hello friend") == 0  # Debe dar 0, por lo que no cuenta
    assert value("HELLO friend") == 0  # Debe dar 0, por lo que no cuenta

def test_para_otros_saludos():
    assert value("What's up") == 100
    assert value("bye") == 100
    assert value("good morning") == 100

if __name__ == "__main__":
    pytest.main()
