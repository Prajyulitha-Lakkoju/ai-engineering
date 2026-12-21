import os

from google import genai

from .base import LLMResponse


class GeminiClient:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing")

        self.client = genai.Client(api_key=api_key)

        self.model = "gemini-3.5-flash-lite"

    def generate(self, prompt: str) -> LLMResponse:

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        usage = response.usage_metadata

        return LLMResponse(
            text=response.text or "",
            input_tokens=(
                usage.prompt_token_count if usage else 0
            ),
            output_tokens=(
                usage.candidates_token_count if usage else 0
            )
        )