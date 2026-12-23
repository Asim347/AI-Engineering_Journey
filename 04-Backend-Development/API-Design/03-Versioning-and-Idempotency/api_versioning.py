
from fastapi import FastAPI

app = FastAPI()

# Version 1
@app.get("/api/v1/jobs")
def get_jobs_v1():
    return {
        "jobs": ["Python Developer", "Data Analyst"]
    }

# Version 2
@app.get("/api/v2/jobs")
def get_jobs_v2():
    return {
        "data": [
            {"id": 1, "title": "Python Developer"},
            {"id": 2, "title": "Data Analyst"}
        ],
        "total": 2
    }
