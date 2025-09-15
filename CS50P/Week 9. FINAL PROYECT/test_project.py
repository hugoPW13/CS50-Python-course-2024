import pytest
from project import S

# Test de la función S()
def test_S():
    test_cases = [
        (-5, "You can't have a negative age"),  # Edad negativa
        (10, "You are soo young"),             # Edad entre 1 y 17
        (25, "You can do a lot of things!"),    # Edad entre 18 y 30
        (40, "Do you have a family?"),         # Edad entre 31 y 50
        (60, "You know a lot of things!"),      # Edad entre 51 y 80
        (90, "-You don't afraid Death-"),       # Edad entre 81 y 120
        (150, "Ja Ja Ja")                      # Edad fuera del rango normal
    ]


if __name__ == "__main__":
    pytest.main()
