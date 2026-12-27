
# Variant 1: Zero-shot prompting

ZERO_SHOT_PROMPT = """
Extract job information from the job posting.

Extract the following fields:
- title
- company
- location
- salary_min
- salary_max
- skills
- remote

Job posting:
{job_text}
"""


# Variant 2: Few-shot prompting

FEW_SHOT_PROMPT = """
Extract job information from job postings.

Example 1:

Input:
Python Developer at Google, Bangalore.
Salary: 10-15 LPA.
Skills: Python, FastAPI.

Output:
{{
    "title": "Python Developer",
    "company": "Google",
    "location": "Bangalore",
    "salary_min": 10,
    "salary_max": 15,
    "skills": ["Python", "FastAPI"],
    "remote": null
}}

Example 2:

Input:
Frontend Engineer at Microsoft, Hyderabad.
Skills: React, JavaScript.

Output:
{{
    "title": "Frontend Engineer",
    "company": "Microsoft",
    "location": "Hyderabad",
    "salary_min": null,
    "salary_max": null,
    "skills": ["React", "JavaScript"],
    "remote": null
}}

Now extract information from this posting:

{job_text}
"""


# Variant 3: System-style instructions in the prompt

STRICT_PROMPT = """
You are a professional job information extraction system.

Extract only information explicitly mentioned
in the job posting.

Rules:
1. Never invent information.
2. Never guess missing values.
3. If a field is absent, return null.
4. Do not infer salary from experience or company.
5. Extract only explicitly mentioned skills.
6. Return information matching the provided schema.

Job posting:
{job_text}
"""
