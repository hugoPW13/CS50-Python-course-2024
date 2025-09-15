from datetime import date
import inflect
import sys


def total_minutes(birth, today):
    return (today - birth).days * 24 * 60


def main():
    try:
        birth = date.fromisoformat(input("Date of Birth: "))
    except ValueError:
        sys.exit("Invalid input.")

    minutes = total_minutes(birth, date.today())
    c = inflect.engine()
    print(
        f"{c.number_to_words(minutes, andword='').capitalize()} {c.plural('minute', minutes)}"
    )


if __name__ == "__main__":
    main()
