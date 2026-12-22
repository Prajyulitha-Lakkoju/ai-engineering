
import time

from src.week2.llm_clients.base import LLMClient
from src.week2.cost_calculator.cost import calculate_cost


def monitor_generation(
    client: LLMClient,
    prompt: str,
    model: str,
    prices: dict,
) -> dict:
    """Generate an LLM response and track its usage, latency and cost."""

    start = time.perf_counter()

    response = client.generate(prompt)

    latency = time.perf_counter() - start

    cost = calculate_cost(
        model=model,
        input_tokens=response.input_tokens,
        output_tokens=response.output_tokens,
        prices=prices,
    )

    return {
        "text": response.text,
        "model": model,
        "input_tokens": response.input_tokens,
        "output_tokens": response.output_tokens,
        "total_tokens": response.input_tokens + response.output_tokens,
        "input_cost": cost["input_cost"],
        "output_cost": cost["output_cost"],
        "total_cost": cost["total_cost"],
        "latency_seconds": round(latency, 3),
    }
