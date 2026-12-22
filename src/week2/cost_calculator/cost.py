
import yaml


def load_prices(file_path: str) -> dict:
    """Load model pricing information from a YAML file."""
    with open(file_path, "r") as file:
        data = yaml.safe_load(file)

    return data["models"]


def calculate_cost(
    model: str,
    input_tokens: int,
    output_tokens: int,
    prices: dict,
) -> dict:
    """Calculate input, output, and total API cost."""

    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("Token counts cannot be negative")

    if model not in prices:
        raise ValueError(f"Unknown model: {model}")

    model_prices = prices[model]

    input_cost = (
        input_tokens / 1_000_000
    ) * model_prices["input_price_per_million"]

    output_cost = (
        output_tokens / 1_000_000
    ) * model_prices["output_price_per_million"]

    total_cost = input_cost + output_cost

    return {
        "model": model,
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": total_cost,
    }


if __name__ == "__main__":
    prices = load_prices("src/week2/cost_calculator/prices.yaml")

    result = calculate_cost(
        model="example-model",
        input_tokens=1500,
        output_tokens=300,
        prices=prices,
    )

    print(result)
