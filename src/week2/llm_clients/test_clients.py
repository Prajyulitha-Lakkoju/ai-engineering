from dotenv import load_dotenv
from .base import LLMClient, StructuredLLMClient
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


def run_provider(name, client):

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

def check_protocols():

    providers = [
        ("Groq", GroqClient()),
        ("Gemini", GeminiClient()),
        ("Ollama", OllamaClient()),
    ]

    for name, client in providers:

        print(f"\nChecking {name}")

        print(
            "LLMClient:",
            isinstance(client, LLMClient)
        )

        print(
            "StructuredLLMClient:",
            isinstance(client, StructuredLLMClient)
        )

if __name__ == "__main__":

    check_protocols()
    extractor = StructuredExtractor(
    client=OllamaClient(),
    model=JobPosting)

job = extractor.extract(prompt)

