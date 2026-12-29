"""Random fake system-error generator.

This is a harmless terminal effect. It does not inspect or modify system state.
"""

import os
import random
import time

ERRORS = [
    "CRITICAL ERROR",
    "UNKNOWN ERROR",
    "WINDOW NOT FOUND",
    "BRAIN.EXE STOPPED",
    "404: LOGIC NOT FOUND",
    "ERR_TOO_MUCH_COFFEE",
]


def main() -> None:
    clear_command = "cls" if os.name == "nt" else "clear"
    os.system(clear_command)

    print("Fake Error Generator — press Ctrl+C to stop\n")

    try:
        while True:
            code = random.randint(0, 255)
            address = random.randint(0, 0xFFFF)
            error = random.choice(ERRORS)

            print(f"[{error} {code}] 0x{address:04X}", flush=True)
            time.sleep(random.uniform(0.1, 0.5))
    except KeyboardInterrupt:
        print("\nStopped. No actual errors occurred.")


if __name__ == "__main__":
    main()
