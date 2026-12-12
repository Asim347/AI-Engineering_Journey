# Pydantic – Notes

## 1. What is Pydantic?

Pydantic is a Python library used for data validation.

It checks whether the data we provide matches the expected types and rules.

Install:

```bash
python -m pip install pydantic
```

## 2. BaseModel

`BaseModel` is the base class used to create Pydantic models.

```python
from pydantic import BaseModel

class Job(BaseModel):
    title: str
    company: str
    salary: int

job1 = Job(
    title="Python Developer",
    company="Pakistan Summit US",
    salary=120000
)

print(job1)
print(job1.title)
```

**Important:**
- `BaseModel` creates a Pydantic model.
- `title: str` expects text.
- `salary: int` expects an integer.
- Pydantic validates the data when creating an object.

## 3. Data Validation Errors

Pydantic raises a validation error when the provided data is invalid.

Example:

```python
job1 = Job(
    title="Python Developer",
    company="Pakistan Summit US",
    salary="high"
)
```

This produces a validation error because `"high"` cannot be converted into an integer.

Pydantic can convert compatible values, such as `"120000"` into `120000`.

## 4. Try and Except

We use `try` and `except` to handle errors.

```python
from pydantic import BaseModel, ValidationError

class Job(BaseModel):
    title: str
    company: str
    salary: int

try:
    job1 = Job(
        title="Backend Developer",
        company="Pakistan Summit US",
        salary="high"
    )

    print(job1)

except ValidationError as error:
    print("Invalid job data!")
    print(error)
```

**Explanation:**
- `try`: Runs code that might produce an error.
- `except`: Handles the error if it occurs.
- `ValidationError`: Pydantic's validation error class.

## 5. Optional Fields

Sometimes a field is not required to have a value.

```python
from pydantic import BaseModel

class Job(BaseModel):
    title: str
    company: str
    salary: int
    description: str | None = None
```

**Explanation:**

`str | None = None` means:
- The field can contain text.
- It can also contain `None`.
- You can leave it out when creating the object.

Example:

```python
job1 = Job(
    title="Python Developer",
    company="Pakistan Summit US",
    salary=120000
)

print(job1)
```

## 6. Default Values

We can assign a default value to a field.

```python
class Job(BaseModel):
    title: str
    company: str
    salary: int
    job_type: str = "Full-time"
```

If we don't provide `job_type`, Pydantic automatically uses `"Full-time"`.

## 7. Field Validation

We use `Field()` to add validation rules.

```python
from pydantic import BaseModel, Field

class Job(BaseModel):
    title: str
    company: str
    salary: int = Field(gt=0)
```

**Common Field Rules:**

| Rule | Meaning |
|---|---|
| `gt=0` | Greater than zero |
| `ge=0` | Greater than or equal to zero |
| `lt=100` | Less than 100 |
| `le=100` | Less than or equal to 100 |
| `min_length=3` | Minimum 3 characters |
| `max_length=50` | Maximum 50 characters |

## 8. String Validation

We can validate the length of text fields.

```python
from pydantic import BaseModel, Field

class Job(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    company: str

job1 = Job(
    title="Python Developer",
    company="Pakistan Summit US"
)

print(job1)
```

If the title is `"AI"`, validation fails because it contains fewer than 3 characters.

## 9. Important Concepts Summary

| Concept | Purpose |
|---|---|
| `BaseModel` | Creates data models |
| `ValidationError` | Represents validation errors |
| `try/except` | Handles errors |
| `str | None` | Allows text or None |
| Default value | Provides a value automatically |
| `Field()` | Adds validation rules |
| `gt` | Greater than |
| `min_length` | Minimum text length |
| `max_length` | Maximum text length |

## 10. Remaining Topics

To complete the Pydantic and API lesson, we will cover:

1. Pydantic with FastAPI.
2. `response_model`.
3. Creating a small validated Job API.

---

**Learning Goal:** Use Pydantic models to validate data before it enters or leaves a Python application.