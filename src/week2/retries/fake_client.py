import json
from pathlib import Path

from src.week2.llm_clients.base import LLMClient, LLMResponse


class FakeLLMClient:
    def __init__(self, response_file: Path):
        self.response_file = response_file

    def generate(self, prompt: str) -> LLMResponse:
        with open(self.response_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        return LLMResponse(
            text=data["text"],
            input_tokens=data["input_tokens"],
            output_tokens=data["output_tokens"]
        )