import os

from openai import OpenAI
from typing import Any
from .base import LLMResponse


class GroqClient:

    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        )

        self.model = "openai/gpt-oss-20b"

    def generate(self, prompt: str) -> LLMResponse:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        text = response.choices[0].message.content or ""

        usage = response.usage

        return LLMResponse(
            text=text,
            input_tokens=usage.prompt_tokens if usage else 0,
            output_tokens=usage.completion_tokens if usage else 0
        )

    def generate_structured(
    self,
    prompt: str,
    schema: dict[str, Any]
    ) -> LLMResponse:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "job_posting",
                    "strict": True,
                    "schema": schema
                }
            },
            stream=False
        )

        text = response.choices[0].message.content or ""
        usage = response.usage

        return LLMResponse(
            text=text,
            input_tokens=usage.prompt_tokens if usage else 0,
            output_tokens=usage.completion_tokens if usage else 0
        )

if __name__ == "__main__":
    ...