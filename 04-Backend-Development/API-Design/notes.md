# API Design

## 1. Pagination and Filtering
- **Pagination:** Divides large results into smaller pages.
- **Filtering:** Returns records matching specific conditions.
- `skip`: Number of records to skip.
- `limit`: Maximum records to return.
- Example: `/jobs?skip=0&limit=10&company=Google`

## 2. Dependency Injection
- Provides reusable functions or resources to endpoints.
- FastAPI uses `Depends()` for dependency injection.
- Benefits: Code reuse, less repetition, easier testing.

```python
from fastapi import Depends

def get_username():
    return "Asim"

@app.get("/profile")
def profile(username: str = Depends(get_username)):
    return {"username": username}
```

## 3. API Versioning
- Maintains different API versions without breaking existing clients.
- Example:
  - `/api/v1/jobs`
  - `/api/v2/jobs`

## 4. Idempotency
- Repeated identical requests produce the same intended server-side effect.
- Useful for preventing duplicate operations, such as payments or job creation.
- Idempotency keys identify requests.
- GET, PUT and DELETE are idempotent; POST is generally not.

## Key Takeaways
- Pagination controls result size.
- Filtering selects specific records.
- Dependency Injection reuses logic.
- Versioning supports API changes.
- Idempotency prevents repeated operations from creating duplicate effects.