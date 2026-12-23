
from fastapi import FastAPI

app = FastAPI()

jobs = [
    {"id": 1, "title": "Python Developer", "company": "Google", "salary": 150000},
    {"id": 2, "title": "Data Analyst", "company": "Microsoft", "salary": 90000},
    {"id": 3, "title": "AI Engineer", "company": "Google", "salary": 200000},
    {"id": 4, "title": "Backend Developer", "company": "Amazon", "salary": 120000}
]

@app.get("/jobs")
def get_jobs(
    company: str | None = None,
    min_salary: int = 0,
    skip: int = 0,
    limit: int = 10
):

    # Filter by company
    filtered_jobs = jobs

    if company:
        filtered_jobs = [
            job for job in filtered_jobs
            if job["company"].lower() == company.lower()
        ]

    # Filter by minimum salary
    filtered_jobs = [
        job for job in filtered_jobs
        if job["salary"] >= min_salary
    ]

    # Apply pagination
    return filtered_jobs[skip : skip + limit]
