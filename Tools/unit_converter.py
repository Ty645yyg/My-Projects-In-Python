"""Interactive unit converter for common everyday measurements.

Supported categories: length, mass, and temperature.
Uses only Python's standard library.
"""

from __future__ import annotations

LENGTH_TO_METERS = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.344,
}

MASS_TO_KG = {
    "mg": 0.000001,
    "g": 0.001,
    "kg": 1.0,
    "t": 1000.0,
    "oz": 0.028349523125,
    "lb": 0.45359237,
}


def convert_temperature(value: float, source: str, target: str) -> float:
    source = source.lower()
    target = target.lower()

    if source == "c":
        celsius = value
    elif source == "f":
        celsius = (value - 32) * 5 / 9
    elif source == "k":
        celsius = value - 273.15
    else:
        raise ValueError("Unknown temperature unit.")

    if target == "c":
        return celsius
    if target == "f":
        return celsius * 9 / 5 + 32
    if target == "k":
        return celsius + 273.15
    raise ValueError("Unknown temperature unit.")


def convert_linear(value: float, source: str, target: str, units: dict[str, float]) -> float:
    source = source.lower()
    target = target.lower()

    if source not in units or target not in units:
        raise ValueError("Unsupported unit. Check the unit list.")
    return value * units[source] / units[target]


def main() -> None:
    print("=== Python Unit Converter ===")
    print("Categories: length, mass, temperature")
    print("Length: mm cm m km in ft yd mi")
    print("Mass: mg g kg t oz lb")
    print("Temperature: c f k")
    print("Type q at the category prompt to quit.")

    while True:
        category = input("\nCategory: ").strip().lower()
        if category == "q":
            print("Goodbye!")
            break

        try:
            value = float(input("Value: ").strip())
            source = input("From unit: ").strip()
            target = input("To unit: ").strip()

            if category == "length":
                result = convert_linear(value, source, target, LENGTH_TO_METERS)
            elif category == "mass":
                result = convert_linear(value, source, target, MASS_TO_KG)
            elif category == "temperature":
                result = convert_temperature(value, source, target)
            else:
                print("Unknown category.")
                continue

            print(f"Result: {value:g} {source} = {result:.6g} {target}")
        except ValueError as error:
            print(f"Input error: {error}")


if __name__ == "__main__":
    main()
