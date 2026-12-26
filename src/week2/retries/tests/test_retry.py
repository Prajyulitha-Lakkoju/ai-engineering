import asyncio

from src.week2.retries.retry import RateLimitError, retry_async
import pytest
def test_semaphore_limits_concurrent_requests():
    async def run_test():
        semaphore = asyncio.Semaphore(2)

        active_requests = 0
        max_active_requests = 0

        async def fake_api():
            nonlocal active_requests, max_active_requests

            active_requests += 1
            max_active_requests = max(
                max_active_requests,
                active_requests
            )

            await asyncio.sleep(0.05)

            active_requests -= 1
            return "Success"

        async def run_request():
            return await retry_async(
                fake_api,
                semaphore,
                max_retries=0
            )

        tasks = [run_request() for _ in range(10)]

        results = await asyncio.gather(*tasks)

        assert len(results) == 10
        assert all(result == "Success" for result in results)
        assert max_active_requests == 2

    asyncio.run(run_test())

def test_retry_fails_after_max_retries():
    attempts = 0

    async def failing_api():
        nonlocal attempts
        attempts += 1
        raise RateLimitError("Still rate limited")

    async def run_test():
        semaphore = asyncio.Semaphore(2)

        with pytest.raises(RateLimitError, match="Still rate limited"):
            await retry_async(
                failing_api,
                semaphore,
                max_retries=2,
                base_delay=0,
                max_delay=0
            )

    asyncio.run(run_test())

    assert attempts == 3

def test_retry_async_recovers_after_rate_limit(fake_client):
    attempts = 0

    async def fake_generate():
        nonlocal attempts
        attempts += 1

        # Simulate temporary API failures
        if attempts < 3:
            raise RateLimitError("Too many requests")

        # Return the recorded response after recovery
        return fake_client.generate("Explain Python")

    async def run_test():
        semaphore = asyncio.Semaphore(2)

        return await retry_async(
            fake_generate,
            semaphore,
            max_retries=2,
            base_delay=0,
            max_delay=0
        )

    response = asyncio.run(run_test())

    assert attempts == 3
    assert response.text == "Python is a programming language."