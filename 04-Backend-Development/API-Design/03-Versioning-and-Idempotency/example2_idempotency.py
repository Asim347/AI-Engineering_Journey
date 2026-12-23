
from fastapi import FastAPI, Header

app = FastAPI()

# Temporary storage
jobs = []
processed_keys = {}

@app.post("/jobs")
def create_job(
    title: str,
    idempotency_key: str = Header()
):

    # Check whether this request was already processed
    if idempotency_key in processed_keys:
        return processed_keys[idempotency_key]

    # Create the job only once
    job = {
        "id": len(jobs) + 1,
        "title": title
    }

    jobs.append(job)

    response = {
        "message": "Job created successfully",
        "job": job
    }

    # Save response against the key
    processed_keys[idempotency_key] = response

    return response


@app.get("/jobs")
def get_jobs():
    return jobs
