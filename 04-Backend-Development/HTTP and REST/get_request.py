
import asyncio
import httpx


async def get_user():

    url = "https://jsonplaceholder.typicode.com/users/1"

    headers = {
        "Accept": "application/json"
    }

    async with httpx.AsyncClient() as client:

        response = await client.get(url, headers=headers)

        print("Status:", response.status_code)
        print("Headers:", response.headers)
        print("User Data:", response.json())


asyncio.run(get_user())
