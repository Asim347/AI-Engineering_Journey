import asyncio
import httpx

async def fetch_data():
    async with httpx.AsyncClient() as Client:
        response = await Client.get(
           "https://jsonplaceholder.typicode.com/users/1"
        )

        data = response.json()
        print(data["name"])



asyncio.run(fetch_data())
