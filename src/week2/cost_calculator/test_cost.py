
import pytest

from src.week2.cost_calculator.cost import calculate_cost, load_prices
from src.week2.cost_calculator.usage import extract_usage, track_cost
from src.week2.cost_calculator.monitor import monitor_generation
from src.week2.llm_clients.base import LLMResponse

from pathlib import Path

# Load pricing data once for all tests
PRICES = load_prices(
    Path(__file__).parent / "prices.yaml"
)

# def test_monitor_response():
#     result = monitor_response(
#         api_response=API_RESPONSE,
#         model="example-model",
#         prices=PRICES,
#         latency=2.45678,
#     )

#     assert result["input_tokens"] == 1500
#     assert result["output_tokens"] == 300
#     assert result["total_cost"] == pytest.approx(0.00135)
#     assert result["latency_seconds"] == 2.457

# PRICES = {
#     "example-model": {
#         "input_price_per_million": 0.50,
#         "output_price_per_million": 2.00,
#         "effective_from": "2026-01-01",
#     }
# }

class FakeLLMClient:

    def generate(self, prompt: str) -> LLMResponse:
        return LLMResponse(
            text="An LLM is a language model.",
            input_tokens=1500,
            output_tokens=300,
        )


def test_monitor_generation():

    client = FakeLLMClient()

    result = monitor_generation(
        client=client,
        prompt="Explain LLMs",
        model="example-model",
        prices=PRICES,
    )

    assert result["text"] == "An LLM is a language model."
    assert result["input_tokens"] == 1500
    assert result["output_tokens"] == 300
    assert result["total_tokens"] == 1800
    assert result["total_cost"] == pytest.approx(0.00135)
    assert result["latency_seconds"] >= 0


def test_calculate_cost():
    result = calculate_cost(
        "example-model", 1500, 300, PRICES
    )

    assert result["input_cost"] == pytest.approx(0.00075)
    assert result["output_cost"] == pytest.approx(0.0006)
    assert result["total_cost"] == pytest.approx(0.00135)


def test_zero_tokens():
    result = calculate_cost(
        "example-model", 0, 0, PRICES
    )

    assert result["total_cost"] == 0


def test_only_input_tokens():
    result = calculate_cost(
        "example-model", 1000, 0, PRICES
    )

    assert result["total_cost"] == pytest.approx(0.0005)


def test_only_output_tokens():
    result = calculate_cost(
        "example-model", 0, 1000, PRICES
    )

    assert result["total_cost"] == pytest.approx(0.002)


def test_negative_tokens():
    with pytest.raises(ValueError):
        calculate_cost("example-model", -100, 200, PRICES)


def test_unknown_model():
    with pytest.raises(ValueError):
        calculate_cost("unknown-model", 100, 100, PRICES)


API_RESPONSE = {
    "usage": {
        "prompt_tokens": 1500,
        "completion_tokens": 300,
        "total_tokens": 1800,
    }
}


def test_extract_usage():
    result = extract_usage(API_RESPONSE)

    assert result == {
        "input_tokens": 1500,
        "output_tokens": 300,
        "total_tokens": 1800,
    }


def test_extract_usage_missing_data():
    with pytest.raises(ValueError):
        extract_usage({"choices": []})


def test_track_cost():
    result = track_cost(
        api_response=API_RESPONSE,
        model="example-model",
        prices=PRICES,
    )

    assert result["total_tokens"] == 1800
    assert result["total_cost"] == pytest.approx(0.00135)
    assert result["model"] == "example-model"
