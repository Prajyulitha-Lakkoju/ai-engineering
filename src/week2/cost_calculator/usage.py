
from src.week2.cost_calculator.cost import calculate_cost


def extract_usage(api_response: dict) -> dict:
    """Extract token usage from an LLM API response."""

    usage = api_response.get("usage")

    if usage is None:
        raise ValueError("API response does not contain usage information")

    return {
        "input_tokens": usage["prompt_tokens"],
        "output_tokens": usage["completion_tokens"],
        "total_tokens": usage["total_tokens"],
    }


def track_cost(api_response: dict, model: str, prices: dict) -> dict:
    """Extract token usage and calculate the API cost."""

    usage = extract_usage(api_response)

    cost = calculate_cost(
        model=model,
        input_tokens=usage["input_tokens"],
        output_tokens=usage["output_tokens"],
        prices=prices,
    )

    return {
        "model": model,
        **usage,
        **cost,
    }

if __name__ == "__main__":
    from src.week2.cost_calculator.cost import load_prices

    prices = load_prices(
        "src/week2/cost_calculator/prices.yaml"
    )

    api_response = {
        "choices": [
            {
                "message": {
                    "content": "Hello! How can I help you?"
                }
            }
        ],
        "usage": {
            "prompt_tokens": 1500,
            "completion_tokens": 300,
            "total_tokens": 1800,
        },
    }

    result = track_cost(
        api_response=api_response,
        model="example-model",
        prices=prices,
    )

    print(result)