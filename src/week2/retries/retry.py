import asyncio
import random
from collections.abc import Awaitable, Callable
from typing import TypeVar

T = TypeVar("T")


class RateLimitError(Exception):
    pass


def calculate_backoff(
    attempt: int,
    base_delay: float = 1.0,
    max_delay: float = 10.0,
    jitter: bool = True
) -> float:

    delay = min(base_delay * (2 ** attempt), max_delay)

    if jitter:
        delay = random.uniform(0, delay)

    return delay


async def retry_async(
    func: Callable[[], Awaitable[T]],
    semaphore: asyncio.Semaphore,
    max_retries: int = 3,
    base_delay: float = 1.0,
    max_delay: float = 10.0,
    retry_exceptions: tuple[type[Exception], ...] = (
        TimeoutError,
        RateLimitError
    )
) -> T:

    for attempt in range(max_retries + 1):

        try:
            async with semaphore:
                return await func()

        except retry_exceptions as error:

            if attempt == max_retries:
                raise

            delay = calculate_backoff(
                attempt,
                base_delay,
                max_delay
            )

            print(
                f"Attempt {attempt + 1} failed: {error}. "
                f"Retrying in {delay:.2f} seconds..."
            )

            await asyncio.sleep(delay)

    raise RuntimeError("Unexpected retry loop exit")