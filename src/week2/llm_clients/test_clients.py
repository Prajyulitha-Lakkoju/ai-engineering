from dotenv import load_dotenv

from .base import LLMClient
from .groq_client import GroqClient
from .gemini_client import GeminiClient
from .ollama_client import OllamaClient


load_dotenv()


def ask_llm(client: LLMClient, prompt: str):

    response = client.generate(prompt)

    print("\nResponse:")
    print(response.text)

    print("\nToken usage:")
    print("Input tokens:", response.input_tokens)
    print("Output tokens:", response.output_tokens)
    print(
        "Total tokens:",
        response.input_tokens + response.output_tokens
    )


def test_provider(name, client):

    print("\n" + "=" * 50)
    print(f"Testing {name}")
    print("=" * 50)

    try:
        ask_llm(
            client,
            "Explain what a Python decorator is in two sentences."
        )

        print(f"\n{name} test successful!")

    except Exception as error:
        print(f"\n{name} test failed: {error}")


if __name__ == "__main__":

    providers = [
        ("Groq", GroqClient),
        ("Gemini", GeminiClient),
        ("Ollama", OllamaClient),
    ]

    for name, client_class in providers:

        try:
            client = client_class()
            test_provider(name, client)

        except Exception as error:
            print(f"\nCould not initialize {name}: {error}")