
import asyncio
import httpx


async def create_post():

    url = "https://jsonplaceholder.typicode.com/posts"

    post_data = {
        "title": "Learning REST API",
        "body": "Practicing HTTPX and POST requests",
        "userId": 1
    }

    async with httpx.AsyncClient() as client:

        response = await client.post(url, json=post_data)

        print("Status:", response.status_code)
        print("Response:", response.json())


asyncio.run(create_post())
