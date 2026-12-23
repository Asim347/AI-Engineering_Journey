
import redis
import time

# Connect to Redis
cache = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

def get_jobs():

    # Check cache
    cached_jobs = cache.get("jobs")

    if cached_jobs:
        print("Cache HIT!")
        return cached_jobs

    print("Cache MISS! Fetching from database...")

    # Simulate slow database
    time.sleep(3)

    jobs = "Python Developer, Data Analyst, AI Engineer"

    # Store data for 30 seconds
    cache.set("jobs", jobs, ex=30)

    return jobs


# Test cache
for request in range(1, 5):
    print(f"\nRequest {request}")

    start = time.time()
    result = get_jobs()

    print("Jobs:", result)
    print("Time:", round(time.time() - start, 2), "seconds")

    time.sleep(10)
