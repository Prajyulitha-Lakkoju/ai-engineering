import asyncio

from src.week2.retries.retry import (
    RateLimitError,
    retry_async,
)


async def test_retry_success():
    attempts = 0
    semaphore = asyncio.Semaphore(2)

    async def fake_api():
        nonlocal attempts
        attempts += 1

        print(f"API attempt: {attempts}")

        if attempts <= 2:
            raise RateLimitError("Too many requests")

        return "Success"

    result = await retry_async(
        fake_api,
        semaphore,
        max_retries=3,
        base_delay=0.1,
    )

    print("Result:", result)


async def main():
    await test_retry_success()


if __name__ == "__main__":
    asyncio.run(main())