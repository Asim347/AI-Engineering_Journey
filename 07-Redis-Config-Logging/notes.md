# Structured Logging

## 1. What is Logging?
Logging means recording events that happen inside an application.

Examples:
- Application started.
- User logged in.
- Database connection failed.

## 2. Logging vs print()
- `print()` displays simple messages.
- `logging` records events with severity levels and timestamps.

## 3. Five Logging Levels

| Level | Purpose |
|---|---|
| DEBUG | Detailed information |
| INFO | Normal application activity |
| WARNING | Something might be wrong |
| ERROR | Something failed |
| CRITICAL | Very serious problem |

**Order:** DEBUG → INFO → WARNING → ERROR → CRITICAL

## 4. Basic Logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

logging.info("Application started")
logging.error("Database failed")
```

## 5. Structured Logging Format

```python
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
```

- `asctime` = Date and time.
- `levelname` = Logging level.
- `message` = Actual event description.
- `datefmt` = Timestamp format.

## 6. Important Rules

- `level=logging.DEBUG` displays all five levels.
- `level=logging.INFO` displays INFO and above.
- `level=logging.WARNING` displays WARNING and above.
- `level=logging.ERROR` displays ERROR and CRITICAL.

## 7. Practical Example

```python
jobs = ["Python Developer", "Data Analyst"]

def get_jobs():
    logging.info("User requested jobs")

    if jobs:
        logging.debug("Jobs found successfully")
        return jobs

    logging.warning("No jobs available")
    return []
```

## 8. Key Takeaways

- Logging helps monitor applications and find problems.
- Timestamps show when events happened.
- Logging levels indicate the seriousness of events.
- Use INFO for normal activities, DEBUG for detailed information, and ERROR for failures.
- Use CRITICAL for very serious problems.