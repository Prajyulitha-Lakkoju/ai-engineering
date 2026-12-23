import time

from src.week2.llm_clients.gemini_client import GeminiClient


def main() -> None:
    gemini = GeminiClient()

    prompt = """
    Analyze this job posting and explain the required skills:

    We are hiring a Python AI Engineer in London.
    Salary: GBP 65,000 - GBP 80,000.
    Required skills: Python, FastAPI, LLMs, RAG and PostgreSQL.
    """

    print("Starting Gemini streaming...\n")

    start_time = time.perf_counter()
    first_token_time = None

    stream = gemini.client.models.generate_content_stream(
        model=gemini.model,
        contents=prompt,
    )

    print("Response: ", end="", flush=True)

    for chunk in stream:
        chunk_text = chunk.text or ""

        if chunk_text:
            if first_token_time is None:
                first_token_time = time.perf_counter()

            print(chunk_text, end="", flush=True)

    end_time = time.perf_counter()

    print("\n\n" + "=" * 40)

    if first_token_time is not None:
        ttft = first_token_time - start_time
        print(f"Time to First Token: {ttft:.4f} seconds")
    else:
        print("No text tokens received.")

    total_time = end_time - start_time
    print(f"Total Response Time: {total_time:.4f} seconds")


if __name__ == "__main__":
    main()