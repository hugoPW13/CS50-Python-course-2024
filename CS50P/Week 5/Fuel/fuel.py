def convert(fraction):
    """Convert a string fraction to a percentage"""
    try:
        # Split the input string into numerator (X) and denominator (Y)
        x, y = fraction.split("/")
        x, y = int(x), int(y)

        # Check for invalid cases
        if x > y:
            raise ValueError("Numerator cannot be greater than denominator")
        if y == 0:
            raise ZeroDivisionError("Denominator cannot be zero")

        # Calculate the percentage and round it to the nearest integer
        percentage = round((x / y) * 100)

        # Return the percentage, clamped to the range [0, 100]
        return max(0, min(percentage, 100))

    except ValueError:
        raise ValueError("Invalid input. Please provide a fraction in X/Y format.")
    except ZeroDivisionError:
        raise ZeroDivisionError("Denominator cannot be zero.")


def gauge(percentage):
    """Return a fuel gauge string based on the percentage"""
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


def main():
    # Get input from the user
    fraction = input("Fraction: ")

    try:
        # Convert the input fraction to a percentage
        percentage = convert(fraction)

        # Get the corresponding fuel gauge string
        result = gauge(percentage)

        # Print the result
        print(result)

    except (ValueError, ZeroDivisionError) as e:
        print(f"Error: {e}")

# Ensure this runs only when the script is executed directly
if __name__ == "__main__":
    main()
