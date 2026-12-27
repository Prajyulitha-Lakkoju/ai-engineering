from src.week2.llm_clients.groq_client import GroqClient
from src.week2.structured_extractor import StructuredExtractor

from src.week2.prompt_engineering.schema import PromptJobPosting
from src.week2.prompt_engineering.prompts import (
    ZERO_SHOT_PROMPT,
    FEW_SHOT_PROMPT,
    STRICT_PROMPT,
)
from src.week2.prompt_engineering.test_postings import TEST_POSTINGS


def main():
    client = GroqClient()

    extractor = StructuredExtractor(
        client=client,
        model=PromptJobPosting,
    )

    prompt_variants = {
        "ZERO SHOT": ZERO_SHOT_PROMPT,
        "FEW SHOT": FEW_SHOT_PROMPT,
        "STRICT": STRICT_PROMPT,
    }

    for prompt_name, prompt_template in prompt_variants.items():
        print(f"\n{'=' * 60}")
        print(f"TESTING: {prompt_name}")
        print("=" * 60)

        for index, job_text in enumerate(TEST_POSTINGS, start=1):
            print(f"\nPosting {index}:")
            prompt = prompt_template.format(job_text=job_text)

            try:
                result = extractor.extract(prompt)
                print(result.model_dump_json(indent=2))

            except Exception as error:
                print(f"Extraction failed: {error}")


if __name__ == "__main__":
    main()