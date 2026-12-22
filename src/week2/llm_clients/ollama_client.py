
from openai import OpenAI
from typing import Any

from .base import LLMResponse


class OllamaClient:

    def __init__(self):
        self.client = OpenAI(
            base_url="http://localhost:11434/v1",
            api_key="ollama"
        )

        self.model = "llama3.2"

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
                    "name": "JobPosting",
                    "schema": schema
                }
            }
        )

        text = response.choices[0].message.content or ""

        usage = response.usage

        return LLMResponse(
            text=text,
            input_tokens=usage.prompt_tokens if usage else 0,
            output_tokens=usage.completion_tokens if usage else 0
        )

if __name__ == "__main__":
    from src.week1.job_posting import JobPosting
    client = OllamaClient()

    prompt = """
    Extract this job posting:

    We are hiring a Python AI Engineer at ABC Technologies.
    Location: Bangalore.
    Salary: Not disclosed.
    Skills: Python, LLMs, FastAPI.
    Remote: Yes.
    """

    schema = JobPosting.model_json_schema()

    response = client.generate_structured(
        prompt=prompt,
        schema=schema
    )

    print("RAW LLM RESPONSE:")
    print(response.text)

    job = JobPosting.model_validate_json(response.text)

    print("\nVALIDATED JOB:")
    print(job)

    print("\nTOKEN USAGE:")
    print("Input:", response.input_tokens)
    print("Output:", response.output_tokens)