
from pydantic import BaseModel, Field, ValidationError, model_validator, ConfigDict


# ============================================================
# PART 1: PYTHON TYPE HINTS
# ============================================================

def calculate_salary_bonus(
    salary: float,
    percentage: float
) -> float:
    """
    Calculate bonus based on salary and percentage.
    """
    bonus = salary * (percentage / 100)
    return bonus


salary = 60000
percentage = 10

bonus = calculate_salary_bonus(salary, percentage)

print("\n--- TYPE HINTS ---")
print(f"Salary: {salary}")
print(f"Bonus: {bonus}")


# ============================================================
# PART 2: PYDANTIC MODEL
# ============================================================

class JobPosting(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1)
    company: str = Field(min_length=1)
    location: str = Field(min_length=1)

    salary_min: int | None = Field(ge=0)
    salary_max: int | None = Field(ge=0)

    skills: list[str]
    remote: bool

    # Validate relationship between salary fields
    @model_validator(mode="after")
    def validate_salary_range(self):

        if (
            self.salary_min is not None
            and self.salary_max is not None
            and self.salary_min > self.salary_max
        ):
            raise ValueError(
                "Minimum salary cannot exceed maximum salary"
            )

        return self


# ============================================================
# PART 3: FIVE JOB POSTING DICTIONARIES
# ============================================================

job_postings = [

    # Valid posting 1
    {
        "title": "AI Engineer",
        "company": "Google",
        "location": "Bangalore",
        "salary_min": 1200000,
        "salary_max": 2000000,
        "skills": ["Python", "Machine Learning", "SQL"],
        "remote": False
    },

    # Valid posting 2
    {
        "title": "Python Developer",
        "company": "Microsoft",
        "location": "Hyderabad",
        "salary_min": 800000,
        "salary_max": 1500000,
        "skills": ["Python", "FastAPI", "PostgreSQL"],
        "remote": True
    },

    # Valid posting 3
    {
        "title": "Generative AI Engineer",
        "company": "Amazon",
        "location": "Bangalore",
        "salary_min": 1500000,
        "salary_max": 2500000,
        "skills": ["Python", "LLMs", "LangChain"],
        "remote": True
    },

    # Invalid posting 4: Empty title
    {
        "title": "",
        "company": "Infosys",
        "location": "Mysore",
        "salary_min": 800000,
        "salary_max": 1500000,
        "skills": ["Python", "SQL"],
        "remote": False
    },

    # Invalid posting 5: Minimum salary > Maximum salary
    {
        "title": "Machine Learning Engineer",
        "company": "OpenAI",
        "location": "Remote",
        "salary_min": 2000000,
        "salary_max": 1500000,
        "skills": ["Python", "PyTorch", "Deep Learning"],
        "remote": True
    }
]


# ============================================================
# PART 4: VALIDATE ALL FIVE JOB POSTINGS
# ============================================================

print("\n--- JOB POSTING VALIDATION ---")

valid_jobs = []
invalid_count = 0

for index, data in enumerate(job_postings, start=1):

    print(f"\nChecking Job Posting {index}")

    try:

        # Put a breakpoint on the fifth posting to debug it.
        # This condition ensures it runs only for the failing case.
        # if index == 5:
        #     breakpoint()

        job = JobPosting.model_validate(data)

        valid_jobs.append(job)

        print("VALID")
        print(job)

    except ValidationError as error:

        invalid_count += 1

        print("INVALID")
        print(error)


# ============================================================
# PART 5: DISPLAY VALIDATION SUMMARY
# ============================================================

print("\n--- VALIDATION SUMMARY ---")

print("Total postings:", len(job_postings))
print("Valid postings:", len(valid_jobs))
print("Invalid postings:", invalid_count)


# ============================================================
# PART 6: DISPLAY VALID JOB DETAILS
# ============================================================

print("\n--- VALID JOB DETAILS ---")

for job in valid_jobs:

    print("\nTitle:", job.title)
    print("Company:", job.company)
    print("Location:", job.location)
    print("Salary range:", job.salary_min, "-", job.salary_max)
    print("Skills:", job.skills)
    print("Remote:", job.remote)


# ============================================================
# PART 7: DEMONSTRATE PYDANTIC MODEL CONVERSION
# ============================================================

print("\n--- MODEL CONVERSION ---")

first_job = valid_jobs[0]

# Convert Pydantic model into dictionary
job_dictionary = first_job.model_dump()

print("Dictionary:")
print(job_dictionary)

# Convert Pydantic model into JSON
job_json = first_job.model_dump_json(indent=4)

print("\nJSON:")
print(job_json)
