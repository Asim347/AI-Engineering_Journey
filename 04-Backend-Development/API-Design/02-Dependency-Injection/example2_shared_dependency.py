from fastapi import FastAPI, Depends

app = FastAPI()

# Reusable dependency
def pagination(skip: int = 0, limit: int = 2):
    return {
        "skip": skip,
        "limit": limit
    }

jobs = ["Python Developer", "Data Analyst", "AI Engineer", "ML Engineer"]

@app.get("/jobs")
def get_jobs(params: dict = Depends(pagination)):

    skip = params["skip"]
    limit = params["limit"]

    return jobs[skip : skip + limit]


@app.get("/courses")
def get_courses(params: dict = Depends(pagination)):

    skip = params["skip"]
    limit = params["limit"]

    courses = ["Python", "SQL", "FastAPI", "Machine Learning"]

    return courses[skip : skip + limit]