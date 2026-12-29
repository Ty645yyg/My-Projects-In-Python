"""Generate random passwords using Python's cryptographic random source."""

import secrets
import string


def generate_password(length: int = 16, *, use_symbols: bool = True) -> str:
    """Generate a password with letters, digits, and optional symbols."""
    if not isinstance(length, int) or isinstance(length, bool):
        raise TypeError("length must be an integer")
    if length < 4:
        raise ValueError("length must be at least 4")

    alphabet = string.ascii_letters + string.digits
    if use_symbols:
        alphabet += "!@#$%^&*()-_=+[]{}?"
    return "".join(secrets.choice(alphabet) for _ in range(length))


if __name__ == "__main__":
    print(generate_password(20))
