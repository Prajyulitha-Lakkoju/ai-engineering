import os
from pathlib import Path

from dotenv import load_dotenv

from src.week2.llm_clients.groq_client import GroqClient
from src.week2.cost_calculator.cost import load_prices
from src.week2.cost_calculator.monitor import monitor_generation


# Load API key from .env
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")


# Create Groq client
client = GroqClient()

# Load pricing configuration
prices = load_prices(
    Path(__file__).parent / "prices.yaml"
)

# Temporary test-only pricing.
# These are NOT actual Groq prices.
test_prices = {
    client.model: {
        "input_price_per_million": 0.50,
        "output_price_per_million": 2.00,
    }
}

# Monitor a real API call
result = monitor_generation(
    client=client,
    prompt="Explain how a large language model works in simple terms.",
    model=client.model,
    prices=test_prices,
)

print("\n--- LLM Monitoring Report ---")
print(f"Model: {result['model']}")
print(f"Response: {result['text']}")
print(f"Input tokens: {result['input_tokens']}")
print(f"Output tokens: {result['output_tokens']}")
print(f"Total tokens: {result['total_tokens']}")
print(f"Latency: {result['latency_seconds']} seconds")

print("\nTest-only estimated cost (NOT actual Groq pricing):")
print(f"Total cost: ${result['total_cost']:.8f}")