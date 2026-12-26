import pytest
from pathlib import Path

from src.week2.retries.fake_client import FakeLLMClient


@pytest.fixture
def fake_client():
    response_file = (
        Path(__file__).parent.parent
        / "fixtures"
        / "llm_response.json"
    )

    return FakeLLMClient(response_file)