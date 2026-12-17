import sys


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def main():
    if len(sys.argv) != 3:
        print("Usage: python convert.py <number> <unit>")
        sys.exit(1)

    try:
        value = float(sys.argv[1])
    except ValueError:
        print("Error: temperature must be a number.")
        sys.exit(1)

    unit = sys.argv[2].upper()
    if unit == "C":
        result = celsius_to_fahrenheit(value)
        print(f"{result:.1f} F")
    elif unit == "F":
        result = fahrenheit_to_celsius(value)
        print(f"{result:.1f} C")
    else:
        print(f"Error: unknown unit '{sys.argv[2]}'. Use C or F.")
        sys.exit(1)


if __name__ == "__main__":
    main()
