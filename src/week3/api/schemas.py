from typing import Literal
from pydantic import BaseModel, Field


class ExtractRequest(BaseModel):
    text: str = Field(
        min_length=10,
        description="Job posting text to extract information from"
    )

    provider: Literal["groq", "gemini", "ollama"] = Field(
        default="groq",
        description="LLM provider to use for extraction"
    )

from typing import Any


class ExtractResponse(BaseModel):
    data: dict[str, Any]
    tokens: int
    cost: dict[str, Any]
    latency: float
    request_id: str