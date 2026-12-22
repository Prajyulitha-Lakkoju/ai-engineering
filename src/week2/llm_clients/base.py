from dataclasses import dataclass
from typing import Protocol, Any, runtime_checkable


@dataclass
class LLMResponse:
    text: str
    input_tokens: int
    output_tokens: int

@runtime_checkable
class LLMClient(Protocol):
    def generate(self, prompt: str) -> LLMResponse:
        ...

@runtime_checkable
class StructuredLLMClient(LLMClient, Protocol):
    def generate_structured(
        self,
        prompt: str,
        schema: dict[str, Any]
    ) -> LLMResponse:
        ...