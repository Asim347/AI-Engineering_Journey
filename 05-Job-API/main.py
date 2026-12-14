from fastapi import FastAPI
from model import Job


jobs = []

app = FastAPI()

@app.get("/")
def home():
    return {"Welcome": "To Job API"}

@app.get("/health")
def health():
    return {"Status" : "Healthy"}


@app.post("/jobs")
def create_job(job: Job):
    jobs.append(job)
    return {
        "message": "Job created successfully",
        "job": job
    }


@app.get("/jobs")
def get_jobs():
    return jobs