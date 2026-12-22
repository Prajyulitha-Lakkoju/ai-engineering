
from src.week1.job_posting import JobPosting

from src.week2.structured_extractor import StructuredExtractor

from src.week2.llm_clients.groq_client import GroqClient
from src.week2.llm_clients.gemini_client import GeminiClient
from src.week2.llm_clients.ollama_client import OllamaClient


prompt = """
Extract this job posting:

We are hiring a Python AI Engineer at ABC Technologies.
Location: Bangalore.
Salary: Not disclosed.
Skills: Python, LLMs, FastAPI.
Remote: Yes.
"""


providers = [
    ("Groq", GroqClient),
    ("Gemini", GeminiClient),
    ("Ollama", OllamaClient),
]


for name, client_class in providers:

    print("\n" + "=" * 50)
    print(f"Testing {name}")
    print("=" * 50)

    try:
        client = client_class()

        extractor = StructuredExtractor(
            client=client,
            model=JobPosting
        )

        job = extractor.extract(prompt)

        print("\nVALIDATED JOB:")
        print(job)

        print(f"\n{name} successful!")

    except Exception as error:
        print(f"\n{name} failed: {error}")
