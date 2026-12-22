import os
from pydantic import BaseModel
from google import genai
from typing import Any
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

    def generate_structured(
    self,
    prompt: str,
    schema: dict[str, Any]
) -> LLMResponse:
        
        schema = schema.copy()
        schema.pop("additionalProperties", None)
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_schema": schema
            }
        )

        usage = response.usage_metadata

        return LLMResponse(
            text=response.text or "",
            input_tokens=usage.prompt_token_count if usage else 0,
            output_tokens=usage.candidates_token_count if usage else 0
        )

if __name__ == "__main__":
    ...
    # from src.week1.job_posting import JobPosting

    # client = GeminiClient()

    # prompt = """
    # Extract this job posting:

    # We are hiring a Python AI Engineer at ABC Technologies.
    # Location: Bangalore.
    # Salary: Not disclosed.
    # Skills: Python, LLMs, FastAPI.
    # Remote: Yes.
    # """

    # schema = JobPosting.model_json_schema()

    # # Gemini's schema representation doesn't accept this property.
    # schema.pop("additionalProperties", None)

    # response = client.generate_structured(
    #     prompt=prompt,
    #     schema=schema
    # )

    # print("RAW LLM RESPONSE:")
    # print(response.text)

    # job = JobPosting.model_validate_json(response.text)

    # print("\nVALIDATED JOB:")
    # print(job)

    # print("\nTOKEN USAGE:")
    # print("Input:", response.input_tokens)
    # print("Output:", response.output_tokens)