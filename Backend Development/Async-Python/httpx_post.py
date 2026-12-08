
import asyncio
import httpx


async def send_data():

    url = "https://jsonplaceholder.typicode.com/posts"

    new_post = {
        "title": "Learning Python",
        "body": "Learning API requests with HTTPX",
        "userId": 1
    }

    async with httpx.AsyncClient() as client:

        response = await client.post(url, json=new_post)

        print(response.status_code)
        print(response.json())


asyncio.run(send_data())
