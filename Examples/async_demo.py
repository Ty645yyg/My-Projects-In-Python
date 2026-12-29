"""Demonstrate running asynchronous tasks with asyncio."""

import asyncio


async def greet(name: str, delay: float) -> str:
    """Wait for a short delay and return a greeting."""
    await asyncio.sleep(delay)
    return f"Hello, {name}!"


async def main() -> None:
    """Run several greeting tasks concurrently."""
    results = await asyncio.gather(
        greet("Alex", 0.2),
        greet("Sam", 0.1),
        greet("Taylor", 0.3),
    )
    for result in results:
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
