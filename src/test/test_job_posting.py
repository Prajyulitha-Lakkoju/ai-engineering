
import pytest
from pydantic import ValidationError

from src.week1.job_posting  import JobPosting


# ============================================================
# FIXTURE: Reusable valid job posting
# ============================================================

@pytest.fixture
def valid_job_data():

    return {
        "title": "AI Engineer",
        "company": "Google",
        "location": "Bangalore",
        "salary_min": 1200000,
        "salary_max": 2000000,
        "skills": ["Python", "Machine Learning", "SQL"],
        "remote": False
    }


# ============================================================
# TEST 1: Valid job posting
# ============================================================

def test_valid_job_posting(valid_job_data):

    job = JobPosting.model_validate(valid_job_data)

    assert job.title == "AI Engineer"
    assert job.company == "Google"
    assert job.location == "Bangalore"
    assert job.salary_min == 1200000
    assert job.salary_max == 2000000
    assert job.skills == ["Python", "Machine Learning", "SQL"]
    assert job.remote is False


# ============================================================
# TEST 2: Empty required string fields
# ============================================================

@pytest.mark.parametrize(
    "field",
    ["title", "company", "location"]
)
def test_empty_required_string_fields(valid_job_data, field):

    valid_job_data[field] = ""

    with pytest.raises(ValidationError):
        JobPosting.model_validate(valid_job_data)


# ============================================================
# TEST 3: Missing required fields
# ============================================================

@pytest.mark.parametrize(
    "field",
    [
        "title",
        "company",
        "location",
        "salary_min",
        "salary_max",
        "skills",
        "remote"
    ]
)
def test_missing_required_fields(valid_job_data, field):

    valid_job_data.pop(field)

    with pytest.raises(ValidationError):
        JobPosting.model_validate(valid_job_data)


# ============================================================
# TEST 4: Negative salary validation
# ============================================================

@pytest.mark.parametrize(
    "field",
    ["salary_min", "salary_max"]
)
def test_negative_salary(valid_job_data, field):

    valid_job_data[field] = -1000

    with pytest.raises(ValidationError):
        JobPosting.model_validate(valid_job_data)


# ============================================================
# TEST 5: Invalid salary range
# ============================================================

def test_invalid_salary_range(valid_job_data):

    valid_job_data["salary_min"] = 2000000
    valid_job_data["salary_max"] = 1500000

    with pytest.raises(ValidationError):
        JobPosting.model_validate(valid_job_data)


# ============================================================
# TEST 6: Valid salary range
# ============================================================

def test_valid_salary_range(valid_job_data):

    valid_job_data["salary_min"] = 1000000
    valid_job_data["salary_max"] = 2000000

    job = JobPosting.model_validate(valid_job_data)

    assert job.salary_min <= job.salary_max


# ============================================================
# TEST 7: Skills must be a list of strings
# ============================================================

def test_invalid_skills(valid_job_data):

    valid_job_data["skills"] = "Python"

    with pytest.raises(ValidationError):
        JobPosting.model_validate(valid_job_data)


# ============================================================
# TEST 8: Remote must be boolean
# ============================================================

def test_invalid_remote_value(valid_job_data):

    valid_job_data["remote"] = "not-a-boolean"

    with pytest.raises(ValidationError):
        JobPosting.model_validate(valid_job_data)


# ============================================================
# TEST 9: Salary minimum cannot be greater than maximum
# ============================================================

def test_equal_salary_range(valid_job_data):

    valid_job_data["salary_min"] = 1500000
    valid_job_data["salary_max"] = 1500000

    job = JobPosting.model_validate(valid_job_data)

    assert job.salary_min == job.salary_max
