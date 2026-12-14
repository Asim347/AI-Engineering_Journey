# Lesson 23 – Job API in Memory (FastAPI)

## 1. What is FastAPI?

FastAPI is a Python framework used to build APIs and backend applications.

Install:

```bash
python -m pip install fastapi uvicorn
```

- `FastAPI`: Builds APIs.
- `Uvicorn`: Runs the API server.

Run the application:

```bash
python -m uvicorn main:app --reload
```

Open:
- API: http://127.0.0.1:8000/
- Swagger documentation: http://127.0.0.1:8000/docs

## 2. Creating a FastAPI Application

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"Welcome": "To Job API"}


@app.get("/health")
def health():
    return {"Status": "Healthy"}
```

**Explanation:**

- `FastAPI()` creates the application.
- `@app.get("/")` creates a GET endpoint.
- `home()` is the function that runs when the endpoint is requested.
- `return` sends a JSON response.

## 3. HTTP Methods

HTTP methods tell the API what action to perform.

| Method | Purpose | Example |
|---|---|---|
| GET | Retrieve data | Get all jobs |
| POST | Create data | Add a new job |
| PUT | Replace existing data | Replace a job |
| PATCH | Partially update data | Change salary |
| DELETE | Delete data | Remove a job |

**Remember:**

- GET = Get data.
- POST = Add data.
- PUT = Replace data.
- PATCH = Change part of data.
- DELETE = Remove data.

## 4. Connecting FastAPI with Pydantic

Pydantic validates the data received by FastAPI.

### models.py

```python
from pydantic import BaseModel


class Job(BaseModel):
    id: int
    title: str
    company: str
    salary: int
```

### main.py

```python
from fastapi import FastAPI
from models import Job

app = FastAPI()
```

Importing `Job` allows FastAPI to use the Pydantic model.

Example:

```python
@app.post("/jobs")
def create_job(job: Job):
    return {
        "message": "Job created successfully",
        "job": job
    }
```

**Important:**

`job: Job` means the incoming request data must follow the Job model.

If invalid data is provided, FastAPI returns a validation error.

## 5. In-Memory Storage

In-memory means storing data temporarily in Python rather than in a database.

```python
jobs = []
```

This creates an empty list.

To add a job:

```python
jobs.append(job)
```

To display all jobs:

```python
@app.get("/jobs")
def get_jobs():
    return jobs
```

**Important:** Data stored in this list disappears when the application stops or restarts.

## 6. CRUD Operations

CRUD stands for:

- Create
- Read
- Update
- Delete

### A. Create – POST

```python
@app.post("/jobs", status_code=201)
def create_job(job: Job):
    jobs.append(job)

    return {
        "message": "Job created successfully",
        "job": job
    }
```

Purpose: Add a new job to the list.

### B. Read All – GET

```python
@app.get("/jobs")
def get_jobs():
    return jobs
```

Purpose: Display all stored jobs.

### C. Read One – GET by ID

```python
from fastapi import HTTPException


@app.get("/jobs/{job_id}")
def get_job(job_id: int):

    for job in jobs:
        if job.id == job_id:
            return job

    raise HTTPException(
        status_code=404,
        detail="Job not found"
    )
```

**Explanation:**

- `{job_id}` is a URL parameter.
- `job_id: int` means the ID must be an integer.
- The loop searches for the requested job.
- If no job is found, it returns a 404 error.

Example:

`GET /jobs/1`

### D. Update – PUT

```python
@app.put("/jobs/{job_id}")
def update_job(job_id: int, updated_job: Job):

    for index, job in enumerate(jobs):
        if job.id == job_id:
            jobs[index] = updated_job
            return {
                "message": "Job updated successfully",
                "job": updated_job
            }

    raise HTTPException(
        status_code=404,
        detail="Job not found"
    )
```

Purpose: Replace an existing job with updated data.

### E. Delete – DELETE

```python
@app.delete("/jobs/{job_id}")
def delete_job(job_id: int):

    for index, job in enumerate(jobs):
        if job.id == job_id:
            deleted_job = jobs.pop(index)

            return {
                "message": "Job deleted successfully",
                "job": deleted_job
            }

    raise HTTPException(
        status_code=404,
        detail="Job not found"
    )
```

Purpose: Remove a job from the list.

## 7. HTTPException

`HTTPException` is used to send an HTTP error response when something goes wrong.

Import:

```python
from fastapi import HTTPException
```

Example:

```python
raise HTTPException(
    status_code=404,
    detail="Job not found"
)
```

**Explanation:**

- `raise` raises an exception.
- `HTTPException` creates an HTTP error response.
- `status_code=404` specifies the error code.
- `detail` explains the error.

## 8. HTTP Status Codes

Status codes tell us whether an HTTP request succeeded or failed.

### Successful Responses – 2xx

| Code | Name | Meaning |
|---|---|---|
| 200 | OK | Request successful |
| 201 | Created | New resource created |
| 202 | Accepted | Request accepted for processing |
| 204 | No Content | Successful request with no response body |

### Client Errors – 4xx

| Code | Name | Meaning |
|---|---|---|
| 400 | Bad Request | Invalid request |
| 401 | Unauthorized | Authentication required or invalid |
| 403 | Forbidden | Access is not allowed |
| 404 | Not Found | Requested resource does not exist |
| 405 | Method Not Allowed | HTTP method not supported for that route |
| 409 | Conflict | Request conflicts with existing data |
| 422 | Unprocessable Entity | Request data failed validation |

### Server Errors – 5xx

| Code | Name | Meaning |
|---|---|---|
| 500 | Internal Server Error | Unexpected server error |
| 502 | Bad Gateway | Invalid response from an upstream server |
| 503 | Service Unavailable | Server temporarily unavailable |
| 504 | Gateway Timeout | Upstream server took too long |

**Important examples:**

- 200 = Successfully retrieved data.
- 201 = Successfully created a job.
- 404 = Job not found.
- 422 = Invalid data provided.
- 500 = Unexpected server-side problem.

Note: FastAPI normally returns 200 for a successful endpoint unless you specify another status code. POST endpoints can use `status_code=201` when creating resources.

## 9. HTTPException Examples

### Example: Job Not Found

```python
raise HTTPException(
    status_code=404,
    detail="Job not found"
)
```

### Example: Duplicate Job ID

```python
for job in jobs:
    if job.id == new_job.id:
        raise HTTPException(
            status_code=409,
            detail="Job already exists"
        )
```

### Example: Invalid Access

```python
raise HTTPException(
    status_code=403,
    detail="Access forbidden"
)
```

## 10. Routers in FastAPI

Routers help organize a large API into separate files.

Instead of writing every endpoint in `main.py`, we can create separate route files.

Example folder structure:

```text
05-Job-API/
│
├── main.py
├── models.py
│
└── routers/
    ├── __init__.py
    └── jobs.py
```

### routers/jobs.py

```python
from fastapi import APIRouter

router = APIRouter()


@router.get("/jobs")
def get_jobs():
    return {"message": "All jobs"}


@router.post("/jobs")
def create_job():
    return {"message": "Job created"}
```

### main.py

```python
from fastapi import FastAPI
from routers.jobs import router as jobs_router

app = FastAPI()

app.include_router(jobs_router)
```

**Explanation:**

- `APIRouter()` creates a router.
- `@router.get()` defines a GET endpoint.
- `@router.post()` defines a POST endpoint.
- `include_router()` connects the router to the main application.

## 11. Swagger Documentation

FastAPI automatically generates interactive API documentation.

Open:

http://127.0.0.1:8000/docs

We can:
1. View all endpoints.
2. Click Try it out.
3. Enter JSON data.
4. Click Execute.
5. See the response and status code.

## 12. Important Concepts Summary

| Concept | Purpose |
|---|---|
| FastAPI | Build APIs |
| Uvicorn | Run the API server |
| BaseModel | Define data models |
| Pydantic | Validate incoming data |
| GET | Retrieve data |
| POST | Create data |
| PUT | Replace data |
| PATCH | Partially update data |
| DELETE | Remove data |
| List | Store data temporarily |
| HTTPException | Return HTTP errors |
| APIRouter | Organize API routes |
| Swagger | Test API endpoints |

## 13. Practice Tasks

1. Create a job using POST.
2. Retrieve all jobs using GET.
3. Retrieve one job using its ID.
4. Try an ID that does not exist and observe 404.
5. Update a job using PUT.
6. Delete a job using DELETE.
7. Send invalid salary data and observe 422.
8. Try creating a duplicate ID and return 409.

---

**Learning Outcome:** Build a basic FastAPI application, connect it with Pydantic, create CRUD endpoints, handle HTTP errors, and organize routes using routers.