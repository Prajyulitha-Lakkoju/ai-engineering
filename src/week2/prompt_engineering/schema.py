from pydantic import BaseModel, ConfigDict


class PromptJobPosting(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str | None
    company: str | None
    location: str | None

    salary_min: int | None
    salary_max: int | None

    skills: list[str] | None
    remote: bool | None