from src.week2.llm_clients.groq_client import GroqClient
from src.week2.llm_clients.gemini_client import GeminiClient
from src.week2.llm_clients.ollama_client import OllamaClient


def get_llm_client(provider: str):
    if provider == "groq":
        return GroqClient()

    elif provider == "gemini":
        return GeminiClient()

    elif provider == "ollama":
        return OllamaClient()

    else:
        raise ValueError(f"Unsupported provider: {provider}")