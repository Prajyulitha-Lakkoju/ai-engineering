from typing import TypeVar, Type
from pydantic import BaseModel

from src.week2.llm_clients.base import StructuredLLMClient


T = TypeVar("T", bound=BaseModel)


class StructuredExtractor:

    def __init__(
        self,
        client: StructuredLLMClient,
        model: Type[T]
    ):
        self.client = client
        self.model = model

    def extract(self, prompt: str) -> T:

        schema = self.model.model_json_schema()

        response = self.client.generate_structured(
            prompt=prompt,
            schema=schema
        )

        result = self.model.model_validate_json(response.text)

        return result