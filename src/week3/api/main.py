import time
import uuid

from fastapi import FastAPI, HTTPException

from src.week1.job_posting import JobPosting
from src.week2.structured_extractor import StructuredExtractor
from src.week3.api.provider_factory import get_llm_client
from src.week3.api.schemas import ExtractRequest, ExtractResponse
from src.week2.cost_calculator.cost import calculate_cost, load_prices


app = FastAPI()


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/extract", response_model=ExtractResponse)
def extract_job_posting(request: ExtractRequest):
    request_id = str(uuid.uuid4())
    start_time = time.perf_counter()

    try:
        client = get_llm_client(request.provider)

        extractor = StructuredExtractor(
            client=client,
            model=JobPosting
        )

        result, llm_response = extractor.extract(request.text)

        total_tokens = (
            llm_response.input_tokens
            + llm_response.output_tokens
        )
        cost_info = calculate_cost(
            model=llm_response.model,
            input_tokens=llm_response.input_tokens,
            output_tokens=llm_response.output_tokens,
            prices=load_prices("src/week2/cost_calculator/prices.yaml")
        )
        latency = time.perf_counter() - start_time

        return ExtractResponse(
        data=result.model_dump(),
        tokens=total_tokens,
        cost=cost_info,
        latency=round(latency, 4),
        request_id=request_id
    )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )