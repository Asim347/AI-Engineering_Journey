
from fastapi import FastAPI

app = FastAPI()

# Sample job data
jobs = [
    {"id": 1, "title": "Python Developer"},
    {"id": 2, "title": "Data Analyst"},
    {"id": 3, "title": "AI Engineer"},
    {"id": 4, "title": "Backend Developer"},
    {"id": 5, "title": "ML Engineer"}
]

@app.get("/jobs")
def get_jobs(skip: int = 0, limit: int = 2):

    # Select a portion of jobs
    return jobs[skip : skip + limit]
