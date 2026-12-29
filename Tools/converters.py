"""Small, dependency-free unit conversion helpers."""

def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def kilometers_to_miles(kilometers: float) -> float:
    """Convert kilometers to miles."""
    return kilometers * 0.621371


def miles_to_kilometers(miles: float) -> float:
    """Convert miles to kilometers."""
    return miles / 0.621371


def kilograms_to_pounds(kilograms: float) -> float:
    """Convert kilograms to pounds."""
    return kilograms * 2.2046226218


def pounds_to_kilograms(pounds: float) -> float:
    """Convert pounds to kilograms."""
    return pounds / 2.2046226218


if __name__ == "__main__":
    print(f"20 C = {celsius_to_fahrenheit(20):.1f} F")
    print(f"5 km = {kilometers_to_miles(5):.2f} mi")
