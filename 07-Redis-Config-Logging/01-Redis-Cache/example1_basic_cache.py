import redis
import time

cache = redis.Redis(
    host = "localhost",
    port = 6379,
    decode_responses = True
)

def get_jobs():

    cached_jobs = cache.get("jobs")
    if cached_jobs:
        print("Cache Hit")
        return cached_jobs

    print("Cache Miss. Fetching from database...")

    time.sleep(5)
    job = "Python Developer, AI Engineer, Data Analyst"
    cache.set("jobs", job)

    return job # Test the function
start = time.time()

result = get_jobs()

print("Jobs:", result)
print("Time:", round(time.time() - start, 2), "seconds")
