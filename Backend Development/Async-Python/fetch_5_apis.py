
import asyncio
import httpx
import time


urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/users/1",
    "https://jsonplaceholder.typicode.com/comments/1",
    "https://jsonplaceholder.typicode.com/albums/1",
    "https://jsonplaceholder.typicode.com/todos/1"
]


async def fetch_api(client, url):
    response = await client.get(url)
    return response.status_code, response.json()


async def main():

    async with httpx.AsyncClient() as client:

        # Sequential requests
        start = time.perf_counter()

        for url in urls:
            status, data = await fetch_api(client, url)
            print("Sequential:", status)

        sequential_time = time.perf_counter() - start

        # Concurrent requests
        start = time.perf_counter()

        results = await asyncio.gather(
            *[fetch_api(client, url) for url in urls]
        )

        concurrent_time = time.perf_counter() - start

        for status, data in results:
            print("Concurrent:", status, data)

        print("\n===== TIME COMPARISON =====")
        print("Sequential time:", round(sequential_time, 2), "seconds")
        print("Concurrent time:", round(concurrent_time, 2), "seconds")


asyncio.run(main())
