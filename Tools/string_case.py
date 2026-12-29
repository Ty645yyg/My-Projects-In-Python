"""String case conversion helpers."""

import re


def to_snake_case(value: str) -> str:
    """Convert text such as 'HelloWorld' to 'hello_world'."""
    value = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", value)
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    return re.sub(r"[\s-]+", "_", value).lower()


def to_kebab_case(value: str) -> str:
    """Convert text to lowercase words separated by hyphens."""
    return to_snake_case(value).replace("_", "-")


def to_title_case(value: str) -> str:
    """Capitalize the first letter of each word."""
    return value.title()


if __name__ == "__main__":
    print(to_snake_case("HTTPServer Example"))
    print(to_kebab_case("Hello World"))
    print(to_title_case("python utility module"))
