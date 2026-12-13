
import asyncio
import random


# ============================================================
# PART 1: CONFIGURATION
# ============================================================

TOTAL_CALLS: int = 20
MAX_CONCURRENT_CALLS: int = 5
TIMEOUT_SECONDS: float = 1.0


# ============================================================
# PART 2: FAKE API CALL
# ============================================================

async def fake_api_call(
    call_id: int,
    semaphore: asyncio.Semaphore
) -> str:

    async with semaphore:

        delay: float = random.uniform(0.2, 1.5)

        print(f"API {call_id}: Started (delay={delay:.2f}s)")

        try:

            await asyncio.wait_for(
                asyncio.sleep(delay),
                timeout=TIMEOUT_SECONDS
            )

            print(f"API {call_id}: Completed")

            return f"API {call_id}: Success"

        except TimeoutError:

            print(f"API {call_id}: Timed out")

            return f"API {call_id}: Timeout"


# ============================================================
# PART 3: CREATE AND EXECUTE 20 TASKS
# ============================================================

async def main() -> None:

    semaphore = asyncio.Semaphore(MAX_CONCURRENT_CALLS)

    tasks: list[asyncio.Task[str]] = []

    for call_id in range(1, TOTAL_CALLS + 1):

        task = asyncio.create_task(
            fake_api_call(call_id, semaphore)
        )

        tasks.append(task)


    # Execute all tasks concurrently
    results: list[str] = await asyncio.gather(*tasks)


    # ========================================================
    # PART 4: DISPLAY RESULTS
    # ========================================================

    print("\n--- FINAL RESULTS ---")

    for result in results:
        print(result)

    successful_calls: int = sum(
        1 for result in results
        if "Success" in result
    )

    timed_out_calls: int = TOTAL_CALLS - successful_calls

    print("\n--- SUMMARY ---")

    print("Total calls:", TOTAL_CALLS)
    print("Successful calls:", successful_calls)
    print("Timed out calls:", timed_out_calls)


# ============================================================
# PART 5: ENTRY POINT
# ============================================================

if __name__ == "__main__":
    asyncio.run(main())
